project(
    'onoff',
    version: run_command(
        'sh',
        '-c', '''
        v=$(
            command -v zfr >/dev/null 2>&1 && zfr version 2>/dev/null || true
        )
        if [ -z "$v" ] && [ -f VERSION ]; then
            v=$(head -n1 VERSION | tr -d '\r')
            v=${v#v}
        fi
        if [ -z "$v" ]; then
            v="0.0.0" # FIXED TO 0.0.0, DO NOT MODIFY
        fi
        printf '%s' "$v"
        ''',
        check: false,
    ).stdout().strip(),
    license: 'AGPL-3.0-or-later',
)

project_author = 'Lenik (谢继雷)'
project_email = 'onoff@bodz.net'
project_year = 2026

asciidoctor = find_program('asciidoctor', required: true)
fs = import('fs')

prefix = get_option('prefix')
bindir = prefix / get_option('bindir')
datadir = prefix / get_option('datadir')
mandir = prefix / get_option('mandir')
localedir = prefix / get_option('localedir')
pkgdatadir = datadir / meson.project_name()
pkgdocdir = datadir / 'doc' / meson.project_name()

datetime = run_command(
    'sh',
    '-c', '''
    ts=$(git log -1 --format=%ai 2>/dev/null || true)
    if [ -z "$ts" ]; then
        ts=$(date '+%Y-%m-%d %H:%M:%S %z')
    fi
    DATE=${ts%% *}
    rest=${ts#* }
    TIME=${rest%% *}
    printf '%s %s' "$DATE" "$TIME"
    ''',
    check: false,
).stdout().strip().split(' ')

conf = configuration_data()
conf.set('PACKAGE', meson.project_name())
conf.set('PACKAGE_NAME', meson.project_name())
conf.set('PACKAGE_VERSION', meson.project_version())
conf.set('VERSION', meson.project_version())
conf.set('PACKAGE_STRING', meson.project_name() + ' ' + meson.project_version())
conf.set('PACKAGE_BUGREPORT', project_email)
conf.set('PACKAGE_URL', 'https://github.com/lenik/onoff')
conf.set('DATE', datetime[0])
conf.set('TIME', datetime[1])
conf.set('pkgdatadir', pkgdatadir)
conf.set('localedir', localedir)

app_scripts = [
    'onoff.in',
    'onoff-img.in',
]

foreach script : app_scripts
    name = fs.stem(script.split('/')[-1])
    configured = configure_file(
        input: script,
        output: name,
        configuration: conf,
    )
    install_data(configured, install_dir: bindir, install_mode: 'rwxr-xr-x')
endforeach

install_symlink(
    'on',
    pointing_to: 'onoff',
    install_dir: bindir,
)

install_symlink(
    'off',
    pointing_to: 'onoff',
    install_dir: bindir,
)

setup_scripts = [
    'postinst.in',
    'prerm.in',
]

foreach script : setup_scripts
    name = fs.stem(script.split('/')[-1])
    configured = configure_file(
        input: script,
        output: name,
        configuration: conf,
    )
    install_data(
        configured,
        install_dir: datadir / 'setup' / meson.project_name(),
        install_mode: 'rwxr-xr-x',
    )
endforeach

install_subdir(
    'mapping',
    install_dir: pkgdatadir,
)

install_data(
    'completions/onoff.bash',
    install_dir: datadir / 'bash-completion' / 'completions',
    rename: 'onoff',
)

install_data(
    [
        'LICENSE',
        'README.md',
        'README-zh_CN.md',
    ],
    install_dir: pkgdocdir,
)

man_pages = [
    'man/onoff.adoc',
    'man/onoff-img.adoc',
]

foreach adoc : man_pages
    name = fs.stem(adoc.split('/')[-1])
    custom_target(
        name + '-man',
        input: adoc,
        output: name + '.1',
        command: [
            asciidoctor,
            '-b', 'manpage',
            '-a', 'project-version=' + meson.project_version(),
            '-a', 'project-year=@0@'.format(project_year),
            '-a', 'project-author=' + project_author,
            '-a', 'project-email=' + project_email,
            '-o', '@OUTPUT@',
            '@INPUT@',
        ],
        build_by_default: true,
        install: true,
        install_dir: mandir / 'man1',
    )
endforeach

man_locales = [
    'ar',
    'de',
    'es_MX',
    'fr',
    'it',
    'ja',
    'ko',
    'zh_CN',
]

foreach loc : man_locales
    subdir('man' / loc)
endforeach

subdir('po')

run_target(
    'posync',
    command: [
        find_program('zfr'),
        'translate',
        '--sync',
        '-C', meson.project_source_root(),
    ],
)

run_target(
    'look',
    command: [
        find_program('zfr'),
        'build',
        '--look',
        '-C', meson.project_source_root(),
        '-b', meson.project_build_root(),
    ],
)
