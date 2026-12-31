# Publishing mylsh to PyPI

The ready-built files are in `dist/`.

1. Create an account at https://pypi.org, turn on 2FA and create an API token.
   Do the same at https://test.pypi.org for a trial run.
2. `pip install twine build`
3. Trial: `twine upload --repository testpypi dist/*`
4. Release: `twine upload dist/*`
   (username `__token__`, password is the token). Never commit the token.

For a new version, change `version` in pyproject.toml, delete `dist/`,
run `python -m build`, then upload again. A version cannot be re-uploaded.

Push to GitHub:

    git init && git add . && git commit -m "mylsh 0.1.0"
    git branch -M main
    git remote add origin https://github.com/Parasuraman24/mylsh.git
    git push -u origin main

Before releasing: keep LICENSE and the attribution in README.md (MIT requires it).
