import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_go_binary(host):
    go = host.file('/usr/local/go/bin/go')

    assert go.exists
    assert go.is_executable


def test_go_path_profile(host):
    profile = host.file('/etc/profile.d/go_path.sh')

    assert profile.exists
