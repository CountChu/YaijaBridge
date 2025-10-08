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
import arrow
from types import SimpleNamespace

from Count import cnt_config

{% for command in commands -%}
import cmd_{{command.auto.name}}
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
    ctx.obj.cmd = ctx.obj.cfg['cmd']['{{command.name}}']

    # fill ctx.obj.params with passed parameters line by line.

    ___

    cmd_{{command.auto.name}}.handle(ctx.obj)


{% endfor %}
{% for usage in usages -%}
# {{usage}}
{% endfor %}
@click.group()
@click.option('-c', '--config', default='config.yaml')
___
@click.pass_context
def cli(ctx, config, ___):

    # Load config from config.yaml, and get app

    cfg = cnt_config.load_app_config(config)

    # Load cmd config from config.yaml by invoked subcommand.

    cmd = cfg['cmd'][ctx.invoked_subcommand]

    # ctx.obj is a class instance with params, cfg, ___,
    # so that I can access cfg such that ctx.obj.cfg.

    ctx.obj = SimpleNamespace(
        params=ctx.params,
        cfg=cfg,
        cmd=cmd,
        today = arrow.now().format('YYYY-MM-DD'),
        ) 

{% for command in commands -%}
cli.add_command({{command.auto.name}})
{% endfor %}
if __name__ == '__main__':
    cli()




