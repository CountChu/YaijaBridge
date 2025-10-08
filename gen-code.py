#
# Usages: 
#       python gen-code.py [-c config.yml] -a 03-InvCrawlNew.yaml
#       python gen-code.py [-c config.yml] deploy [--force]
#

import click  
import jinja2 
from types import SimpleNamespace
from pathlib import Path
import arrow
import sys

from Count import cnt_config

import cmd_gen

br = breakpoint

# python gen-code.py [-c config.yml] [gen] -a 03-InvCrawlNew.yaml

@click.command()
@click.option(
    '-a', 
    '--apps', 
    required=True, 
    help='Path to the apps file'
)
@click.pass_context
def gen(ctx, apps): 
    ctx.obj.params['apps'] = apps
    cmd_gen.handle(ctx.obj)

# python gen-code.py [-c config.yml] deploy [--force]

@click.command() 
@click.option(
    '--force', 
    is_flag=True, 
    help='Force deployment even if conditions are not met'
) 
@click.pass_context
def deploy(ctx, force):
    br()


# python gen-code.py [-c config.yaml] COMMAND [ARGS...]

@click.group(invoke_without_command=True) 
@click.option(
    '-c', 
    '--config', 
    default='config.yaml', 
    help='Path to the configuration file (default: config.yml)'
)
@click.option(
    '-a', 
    '--apps', 
    help='Path to the apps file'
)
@click.pass_context 
def cli(ctx, config, apps):
    cfg = cnt_config.load_app_config(config)

    ctx.obj = SimpleNamespace(
        params=ctx.params,
        cfg=cfg,
    )
    
    if ctx.invoked_subcommand is None:
        if apps != None:
            ctx.invoke(gen, apps=apps)
        else:
            print('No apps provided. Use -a option to specify an apps YAML.')
            sys.exit(1)

cli.add_command(gen)
cli.add_command(deploy)


if __name__ == '__main__':
    cli()
