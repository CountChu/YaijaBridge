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
#       Created on {{today}}
#       Updated on {{today}}
#

import click
from types import SimpleNamespace
from pathlib import Path

from Count import cnt_config

br = breakpoint

def handle(ctx):
    br()

{% for usage in usages -%}
# {{usage}}
{% endfor -%}


@click.command()
@click.option('-c', '--config', default='config.yaml')
___
@click.pass_context
def cli(ctx, config, ___):

    # Load config from config.yaml, and get app

    cfg = cnt_config.load_app_config(config)

    # ctx.obj is a class instance with params, cfg, ___,
    # so that I can access cfg such that ctx.obj.cfg.

    ctx.obj = SimpleNamespace(
        params=ctx.params,
        cfg=cfg,
        ) 

    # Handle the context.

    handle(ctx.obj)

if __name__ == '__main__':
    cli()




