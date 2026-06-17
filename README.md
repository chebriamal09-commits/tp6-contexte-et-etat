# TP 6 : L'état et le contexte d'un agent

## Objectif

Ce TP a pour objectif de comprendre la différence entre le contexte et l'état d'un agent.

- Le contexte contient des informations fournies à l'invocation de l'agent.
- L'état permet de mémoriser des informations pendant une conversation grâce à un checkpointer.

## Structure

```text
tp6-contexte-et-etat/
├── agent_context.py
├── agent_state.py
├── pyproject.toml
├── .env.example
├── .gitignore
└── README.md
```

## Partie 1 à 4 : Contexte

Le fichier `agent_context.py` contient :

- la classe `ColourContext`
- un agent sans accès aux tools
- un agent avec tools pour lire le contexte
- un exemple de changement de contexte

Exécution :

```bash
uv run --active python agent_context.py
```

## Partie 5 et 6 : État

Le fichier `agent_state.py` contient :

- la classe `CustomState`
- un tool `update_favourite_colour`
- un tool `read_favourite_colour`
- un checkpointer `InMemorySaver`

Exécution :

```bash
uv run --active python agent_state.py
```

## Installation

```bash
uv sync
```

## Résultat attendu

L'agent peut lire le contexte fourni à l'invocation et peut aussi mémoriser la couleur préférée de l'utilisateur dans l'état de la conversation.

## Auteur

Amal Chebri
