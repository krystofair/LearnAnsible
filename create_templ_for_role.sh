#!/bin/bash

set -xe

ROLE_DIR_TEMPLATE_NAME="role-change_my_name"

mkdir $ROLE_DIR_TEMPLATE_NAME
mkdir $ROLE_DIR_TEMPLATE_NAME/{tasks,handlers,files,vars,defaults,meta}

for dir in $(ls -d $ROLE_DIR_TEMPLATE_NAME/*); do
  echo "---" > $dir/main.yml
  echo -n "..." >> $dir/main.yml
done

# extras without main.yml, templates = jinja2 files with .j2 ext
mkdir $ROLE_DIR_TEMPLATE_NAME/{library,module_utils,lookup_plugins,templates}

