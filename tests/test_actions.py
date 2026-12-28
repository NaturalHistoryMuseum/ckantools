from unittest.mock import Mock

import pytest
from ckan.plugins import toolkit

from ckantools.decorators.actions import action, wrap_action_function


@pytest.fixture
def check_access(monkeypatch):
    check = Mock()
    monkeypatch.setattr(toolkit, 'check_access', check)
    return check


def test_injected_parameters_with_defaults(check_access):
    @action({'count': [lambda value: int(value)]}, 'Example')
    def example(count, context=None, data_dict=None, original_data_dict=None, limit=5):
        return count, context, data_dict, original_data_dict, limit

    wrapped = wrap_action_function('example', example)
    context = {'user': 'tester'}
    data = {'count': '03'}
    count, ctx, validated, original, limit = wrapped(context, data)

    assert ctx is context
    assert validated == {'count': 3}
    assert original == {'count': '03'}
    assert original is not data
    assert count == 3
    assert limit == 5
    check_access.assert_called_once_with('example', context, validated)


def test_keyword_only_injection(check_access):
    @action({'name': []}, 'Example')
    def example(context, name='default', *, original_data_dict=None):
        return context, name, original_data_dict

    wrapped = wrap_action_function('example', example)
    assert wrapped({}, {'name': 'sample'}) == ({}, 'sample', {'name': 'sample'})
