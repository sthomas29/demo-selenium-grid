# Application de démo de selenium grid

## 1) Prérequis

- Python disponible [ici](https://www.python.org/downloads/)
- Docker (installation [Linux](https://docs.docker.com/engine/install/) / [Windows](https://docs.docker.com/desktop/setup/install/windows-install/))

Pour faire tourner selenium grid en standalone sur votre poste, vous aurez besoin de :  
- une JVM Java > v11 disponible [ici](https://www.java.com/fr/download/manual.jsp)
- de selenium grid disponible [ici](https://www.selenium.dev/downloads/)

## 2) Utilisation du webdriver
```
python -m pytest test_local.py
```

## 3) Démarrage Standalone
L'infrastructure grid peut être lancée en Standalone sur votre poste :
> Attention, chaque élément de l'infrastructure grid (hub & nodes) doivent être lancé dans son terminal respectif)

### Lancement du hub
```
java -jar selenium-server-4.52.0.jar hub
```

### Lancement du/des nodes
```
java -jar selenium-server-4.52.0.jar node --hub http://<ip_hub>:<port_hub>
```

Par défault le 1er node est sur le port **5555**.

Les autres nodes devront avoir leur propre port à déterminer sur chaque node avec ``` --port XXXX```

L'interface web du hub permet de suivre la charge et la disponibilité des nodes :
- [http://localhost:4444](http://localhost:4444)
- [http://<IP_LOCALE>:4444](http://localhost:4444)
---
## 4) Lancement de l'infrastructure distante

L'infrastructure ```docker``` est composée de :

- Un hub selenium grid
- Trois nodes grid (chrome, firefox, edge)
- Une  application de démo basique en html/js

Pour démarrer l'ensemble :
```
docker compose up -d
```
Pour arrêter l'ensemble :
```
docker compose down
```

### Lancement des tests
Exécution des tests via ```selenium grid``` :

- Un seul worker :
    ```
    python -m pytest -v tests/
    ```

- Plusieurs workers (ici 3 workers)
    ```
    python -m pytest -v -n 3 tests/
    ```
 
### Augmentation du nombre de node
Il est possible avec le paramètre ```--scale``` de déterminer le nombre de nodes souhaités dans l'infrastructure.

```
docker compose up -d --scale chrome=3 --scale firefox=2 --scale edge=1
```
Cette commande démarre :
- 3 nodes ***Chrome***
- 2 nodes ***Firefox***
- 1 node ***Edge***