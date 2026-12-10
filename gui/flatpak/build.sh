#!/bin/bash
wget https://raw.githubusercontent.com/flatpak/flatpak-builder-tools/master/pip/flatpak-pip-generator.py -O flatpak-pip-generator.py
pip install packaging requirements-parser
python flatpak-pip-generator.py -r requirements.txt -o python3-requirements.json --prefer-wheels=cryptography,libipld,pydantic_core --runtime=org.kde.Sdk//6.11
flatpak-builder --force-clean flatpak-build-dir --install-deps-from flathub --user --install uk.harrywalker.tealfm-rpc.json