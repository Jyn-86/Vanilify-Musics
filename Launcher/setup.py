from setuptools import setup, find_packages

setup(
    name='nom_de_votre_projet',
    version='1.0.0',
    packages=find_packages(),
    install_requires=[
        'tk==0.1.0',
        'customtkinter',
        'pydub==0.25.1',
        'pillow==10.2.0',
        'python-vlc==3.0.20123',
        'pytube==15.0.0'
    ],
    entry_points={
        'console_scripts': [
            'votre_commande=votre_module:fonction_principale',
        ],
    },
)
