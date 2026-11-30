"""Collect local HTML image references so packaged README galleries work."""
from html.parser import HTMLParser


def readme_images(root):
    class Images(HTMLParser):
        def handle_starttag(self, tag, attrs):
            if tag == 'img':
                source = dict(attrs).get('src', '')
                if source.startswith('previews/'):
                    path = (root / source).resolve()
                    assert path.is_relative_to(root.resolve()) and path.is_file(), source
                    images.add(source)
    images = set()
    Images().feed((root / 'README.md').read_text(encoding='utf8'))
    return sorted(images)
