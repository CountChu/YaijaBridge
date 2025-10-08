#
# FILENAME.
#       cmd_{{name}}.py - Command {{auto.name}} Python Module.
#
# FUNCTIONAL DESCRIPTION.
#       A python module handles the {{name}} command.
#
# NOTICE.
#       Author: {{authorEmail}} ({{authorName}})
#       Created on {{auto.today}}
#       Updated on {{auto.today}}
#

from Count.cnt_command import Command

br = breakpoint


class Command{{auto.name}}(Command):
    def __init__(self, ctx):
        super().__init__(ctx)

    def run(self):
        #file_id = self.ctx.cmd["input"]["file"]
        br()
