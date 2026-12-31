"""Shared saved-evidence assertions for Portfolio tests only.

Project-specific scientific inventories remain in the project tests.
This module is not imported by notebooks, report builders or acquisition code.
"""
import json


def assert_scientific_fields(*traces):
    for field in ('x', 'y', 'z', 'customdata', 'error_x', 'error_y', 'type'):
        assert all((field in trace) == (field in traces[0]) for trace in traces), field
        if field in traces[0]:
            assert all(trace[field] == traces[0][field] for trace in traces), field


def assert_chart_inventory(root, mounted_names, retained_only, *, label_prefix,
                           label_suffix='title'):
    """Check the ordered report selection separately from saved scientific evidence."""
    def descriptor(name):
        return {'id': 'plot-' + name.replace('_', '-'),
                'path': f'outputs/figures/{name}.json',
                'label': f'{label_prefix}.{name}.{label_suffix}'}

    mounted = [descriptor(name) for name in mounted_names]
    saved = [descriptor(name) for name in (*mounted_names, *retained_only)]
    declared = json.loads((root / 'project.json').read_text(encoding='utf-8'))['report']['charts']
    assert declared == mounted, 'Mounted report chart selection or descriptor differs'
    assert len({item['id'] for item in saved}) == len(saved)
    assert len({item['path'] for item in saved}) == len(saved)
    return mounted, saved
