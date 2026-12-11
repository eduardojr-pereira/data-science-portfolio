"""Responsibility: Present a canonical Plotly chart specification as a native notebook output.
Boundaries: No analytical calculation, model fitting, export writes or network access.
"""
import json
import os
from pathlib import Path
import sys

MIME = 'application/vnd.plotly.v1+json'


def _design_root(project):
    """Resolve the explicit checkout, then the canonical name or an existing legacy local folder."""
    configured = os.environ.get('EP_BRAND_ROOT')
    if configured is not None:
        return Path(configured).resolve()
    parent = Path(project).resolve().parents[2]
    canonical = parent / 'design-system'
    legacy = parent / 'ep-brand-assets'
    # Never silently replace an explicit or existing canonical checkout with another.
    return (canonical if canonical.exists() or not legacy.exists() else legacy).resolve()


def figure_bundle(project, ident, specification, *, locale='en', theme='light', local=None):
    """Reuse the EP presentation contract; return a serializable IPython MIME bundle."""
    project = Path(project).resolve()
    ep = _design_root(project)
    tools = ep / 'tools'
    if not (tools / 'plotly_presentation.py').is_file():
        raise FileNotFoundError('Set EP_BRAND_ROOT to the matching Design System checkout')
    if str(tools) not in sys.path:
        sys.path.insert(0, str(tools))
    from plotly_presentation import notebook_figure
    import plotly.io as pio
    if local is None:
        local = json.loads((project / 'translations.json').read_text(encoding='utf-8'))
    figure, config = notebook_figure(ident, specification, local=local, root=ep, locale=locale, theme=theme)
    payload = json.loads(pio.to_json(figure, validate=True, remove_uids=False))
    payload['config'] = config
    return {MIME: payload, 'text/plain': f'Plotly figure: {ident}'}


def display_chart(project, ident, specification, *, locale='en', theme='light', local=None):
    from IPython.display import display
    display(figure_bundle(project, ident, specification, locale=locale, theme=theme, local=local), raw=True)


def export_chart_set(project, specs, messages, destination):
    """Write a complete explicit report candidate to a new directory, never to a checkout."""
    project = Path(project).resolve()
    target = Path(destination).expanduser().resolve()
    if target.exists() or target.is_relative_to(project) or any((p / '.git').exists() for p in (target, *target.parents)):
        raise ValueError('Choose a new external chart export directory')
    (target / 'content/charts').mkdir(parents=True)
    for name, chart in specs.items():
        if Path(name).name != name or not name.endswith('.json'):
            raise ValueError('Invalid chart filename')
        (target / 'content/charts' / name).write_text(json.dumps(chart,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    (target / 'translations.json').write_text(json.dumps(messages,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
