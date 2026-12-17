"""Responsibility: Derive the publication view from private analytical summaries.
Boundaries: No fitting or acquisition; preserve suppression of small outcome counts.
"""
from pathlib import Path
import pandas as pd

CHARTS = ('center_coverage','kmedoids_objective','kmeans_objective','silhouette_gower',
          'silhouette_euclidean','median_ari_gower','median_ari_euclidean',
          'dbscan_noise','hierarchical_dendrogram')
TABLES = ('coverage','model_metrics','stability_summary','sensitivity','associations')


def cluster_summary(profiles):
    outcomes=profiles['outcomes']
    age=profiles['profiles'].loc[profiles['profiles'].feature=='age',['cluster','median']].rename(columns={'median':'median_age'})
    if outcomes.empty and age.empty:
        return pd.DataFrame(columns=['cluster','records','median_age','disease_present','observed_fraction'])
    if outcomes.cluster.isna().any() or age.cluster.isna().any():
        raise ValueError('Missing cluster identifier')
    totals=outcomes.groupby('cluster',sort=True)[['records','disease_present']].sum().reset_index()
    if set(totals.cluster) != set(age.cluster):
        raise ValueError('Incomplete cluster profile join')
    totals=totals.merge(age,on='cluster',validate='one_to_one')
    if (totals.records<5).any():
        raise ValueError('Small cluster: review publication manually')
    totals['observed_fraction']=totals.disease_present/totals.records
    # Suppress the whole outcome column rather than expose a lone suppressed cell via margins.
    if ((totals.disease_present<5)|((totals.records-totals.disease_present)<5)).any():
        totals['disease_present']=None
        totals['observed_fraction']=None
    return totals[['cluster','records','median_age','disease_present','observed_fraction']]


def export_public_view(private, destination):
    """Copy only allowed summaries from a completed private export, into a new directory."""
    private=Path(private).resolve(); destination=Path(destination).resolve()
    if destination.exists() or destination.is_relative_to(private) or any((p/'.git').exists() for p in (destination,*destination.parents)):
        raise ValueError('Choose a new external publication-view directory')
    source=private/'outputs/tables'
    summary=cluster_summary({name:pd.read_csv(source/f'{name}.csv') for name in ('outcomes','profiles')})
    (destination/'outputs/figures').mkdir(parents=True)
    (destination/'outputs/tables').mkdir(parents=True)
    for name in CHARTS:
        (destination/'outputs/figures'/f'{name}.json').write_bytes((private/'outputs/figures'/f'{name}.json').read_bytes())
    for name in TABLES:
        (destination/'outputs/tables'/f'{name}.csv').write_bytes((source/f'{name}.csv').read_bytes())
    summary.to_csv(destination/'outputs/tables/cluster_summary.csv',index=False)


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('private'); parser.add_argument('destination')
    args=parser.parse_args(); export_public_view(args.private,args.destination)
