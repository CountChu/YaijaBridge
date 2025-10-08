#
# FILENAME.
#       {{appName}}.py - {{appExpandedName}} Python Application.
#
# FUNCTIONAL DESCRIPTION.
#       {{appDescription}}
#
#       Usage:
{% for usage in usages -%}
#               {{usage}}
{% endfor -%}
#
# NOTICE.
#       Author: {{authorEmail}} ({{authorName}})
#       Created on {{auto.today}}
#       Updated on {{auto.today}}
#

import click

{% for command in commands -%}
from cmd_{{command.auto.name}} import Command{{command.auto.name2}}
{% endfor %}

br = breakpoint

{% for command in commands -%}
{% for usage in command.usages -%}
# {{usage}}
{% endfor %}
@click.command()
___
@click.pass_context
def {{command.auto.name}}(ctx):
    cmd = Command{{command.auto.name2}}(ctx)
    cmd.run()

{% endfor %}
{% for usage in usages -%}
# {{usage}}
{% endfor %}
@click.group()
@click.option('-c', '--config', default='config.yaml')
___
@click.pass_context
def cli(ctx, config, ___):
    pass


{% for command in commands -%}
cli.add_command({{command.auto.name}})
{% endfor %}
if __name__ == '__main__':
    cli()




