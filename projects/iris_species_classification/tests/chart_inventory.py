"""Iris chart selection and retained scientific evidence shared by its two tests."""
from _test_support import assert_chart_inventory


def chart_contract(root):
    # The report selection is independent of the complete saved scientific inventory.
    mounted_names = ('feature_boxplots', 'petal_scatter', 'model_comparison', 'confusion_matrix', 'pca_explained_variance', 'pca_projection_2d', 'cluster_evaluation', 'cluster_projection')
    retained_only = ('feature_distributions', 'correlation_matrix', 'knn_validation', 'decision_tree', 'pca_projection_3d', 'decision_boundaries', 'pairplot')
    return assert_chart_inventory(
        root, mounted_names, retained_only, label_prefix='content.iris.chart',
        label_suffix='title_text')
