# Actions

Use the `@action` decorator to add actions:
```python
# logic/actions/module_name.py

from ckantools.decorators import action

schema = {
        'parameter_1': [not_missing, str],
        'parameter_2': [ignore_missing, int_validator]
    }

helptext = 'This action only exists as an example, so does not actually do anything.'

@action(schema, helptext, get=False, other_decorator_1, other_decorator_2)
def example_action(parameter_1, parameter_2):
    # ...
```

Or the `@basic_action` decorator if you want to load the action but don't want any of the other features (schema loading, auto auth, etc):
```python
from ckantools.decorators import basic_action

@basic_action
@toolkit.chained_action
def example_action(next_func, context, data_dict):
    # ...
```

And then load the action(s) in `plugin.py`:
```python
# plugin.py

from .logic.actions import module_name
from ckantools.loaders import create_actions
from ckan.plugins import implements, interfaces, SingletonPlugin

class ExamplePlugin(SingletonPlugin):
    implements(interfaces.IActions)

    # IActions
    def get_actions(self):
        return create_actions(module_name)
```

Multiple action modules can also be passed:
```python
...
    # IActions
    def get_actions(self):
        from .logic.actions import create, update, delete
        return create_actions(create, update, delete)
```

Main benefits to using the decorator:

- automatically calls relevant auth function
- injects items defined in schema as function args
- allows you to define long or complex schemas and helptexts without cluttering up code and/or affecting readability
- neater and easier to maintain than having to list out all of the actions you want to load

## Accessing the original input

The action wrapper supplies `context`, `data_dict` (validated input) and
`original_data_dict` (a copy of the input before validation) when you declare
these parameters by name. You can give them defaults or make them keyword-only.

```python
@action(schema, helptext)
def example_action(parameter_1, original_data_dict=None):
    return original_data_dict['parameter_1']
```

When CKAN calls this action, `parameter_1` contains the validated value and
`original_data_dict['parameter_1']` contains the value supplied by the caller.
