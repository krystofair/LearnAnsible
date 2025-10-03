#!/bin/python3
"""
Script for TOX manager. Which will pass a names.
"""

import jinja2
import os, sys

# if inventory already exists - skip creating it.
if os.path.exists('./inventory.yml'):
    exit(0)

try:
    containers=sys.argv[1].split(',')  # tox should pass list of creating environments
except IndexError:
    print("Enter list of containers as first argv")
    exit(-1)

# indent(_, 1, 1) => indent(_, True, True)
source="""kontenery:
  hosts:
{%- for host in containers %}
{{ host|indent(4,1,1) }}:
{{ 'ansible_host:'|indent(6,1,1)}} {{ host }}
{%- endfor %}
"""

template = jinja2.Template(source)

with open('./inventory.yml', 'w', encoding='utf-8') as inventory:
    print(template.render({'containers':containers}), file=inventory)
