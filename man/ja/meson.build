foreach adoc : man_pages
    name = fs.stem(adoc.split('/')[-1])
    custom_target(
        name + '-man-' + loc,
        input: name + '.adoc',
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
        install_dir: mandir / loc / 'man1',
        install_tag: 'man',
    )
endforeach
