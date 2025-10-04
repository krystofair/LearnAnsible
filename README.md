# Testing bash scripts by using Ansible and Tox.

It is about learning mostly Ansible - Tox is short
and I wasn't get him a lot of my attention.

Ansible is goood

## TOX
This is orchestrator of run test, but here it run ansible's playbooks to prepare dockers
containers and copy to it sources. Then run test by pytest.

### TODO here.
- Is a prepare images for test purpose to be stable.
- Install on them python3 to use Ansible with full features.
- Use ansible.git module to testing repo remotely - without using host.


## Treat this repository *with a grain of salt* :>

- It is *Half Static Half Dynamic*.
- It may have redundant tasks.

# Conclusion
1. This building container by Ansible instead of Dockerfile. The same operation must be
   invoked like `apt update && apt upgrade -y` - for example without it
   debian/ubuntu couldn't find *python3.10* package.

2. Managing containers from Ansible perspective, can be more reliable, because it can
   update container without creating new image or something.
   This can automate for example:
   
   `apt update && apt upgrade -y`
   then do from higher level:
   - `podman commit ...`
   - `podman rmi <old_image>` or rename as .todelete in next operation to save one for backup

### -this- prepare better images.
This will ease working with it dramatically I guess.

3. There will be kind of easy to change "connection" for manage other kind of "hardware".

4. Write some handsome Callback plugins and display nicely steps in Pipeline.
