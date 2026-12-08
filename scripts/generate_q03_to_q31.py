import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def make_app_dirs(app_name):
    app_dir = BASE_DIR / 'apps' / app_name
    (app_dir / 'migrations').mkdir(parents=True, exist_ok=True)
    (app_dir / 'templates' / app_name).mkdir(parents=True, exist_ok=True)
    with open(app_dir / '__init__.py', 'w') as f:
        pass
    with open(app_dir / 'migrations' / '__init__.py', 'w') as f:
        pass
    return app_dir

def build_app(app_name, verbose_name, models_code, forms_code, views_code, urls_code, admin_code, templates_dict):
    app_dir = make_app_dirs(app_name)
    with open(app_dir / 'apps.py', 'w', encoding='utf-8') as f:
        f.write(f'''from django.apps import AppConfig

class {app_name.replace('_', ' ').title().replace(' ', '')}Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.{app_name}'
    verbose_name = '{verbose_name}'
''')

    with open(app_dir / 'models.py', 'w', encoding='utf-8') as f:
        f.write(models_code)

    with open(app_dir / 'forms.py', 'w', encoding='utf-8') as f:
        f.write(forms_code)

    with open(app_dir / 'views.py', 'w', encoding='utf-8') as f:
        f.write(views_code)

    with open(app_dir / 'urls.py', 'w', encoding='utf-8') as f:
        f.write(urls_code)

    with open(app_dir / 'admin.py', 'w', encoding='utf-8') as f:
        f.write(admin_code)

    tmpl_dir = app_dir / 'templates' / app_name
    for t_name, t_content in templates_dict.items():
        with open(tmpl_dir / t_name, 'w', encoding='utf-8') as f:
            f.write(t_content)
    print(f"Built {app_name}: {verbose_name}")
