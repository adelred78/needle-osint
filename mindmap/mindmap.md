# Mindmap de l’enquête

Document interne : les cartes montrent les pistes de travail, pas des accusations. Les liens ne sont pas tous de même nature.

## Cartes

- [Vue générale (SVG)](mindmap.svg) · [PNG](mindmap.png) · [source Graphviz](mindmap.dot)
- [Chaînes de découverte (SVG)](chaines.svg) · [PNG](chaines.png) · [source Graphviz](chaines.dot)

![Vue générale](mindmap.svg)

**Légende :** bleu pâle = famille, entourage ou point de départ ; gris clair = observation ou relation déclarée ; jaune pâle = piste ou limite ; gris = explication insuffisante ; bleu foncé = problématique et conclusion. Trait plein = relation documentée ou étape constatée (une déclaration reste déclarative) ; trait discontinu = rapprochement/hypothèse ; pointillé = piste insuffisante. Le journal décrit précisément le degré de certitude.

![Chaînes de découverte](chaines.svg)

## Retrouver les observations

Chaque intervalle J renvoie aux entrées numérotées du [journal](../notes/journal.md). Les identifiants P renvoient à l’[index des captures](../evidence/index.md), qui contient les chemins, URL connues, descriptions et empreintes. Les cartes représentent les observations utiles à l’enquête. Le [registre méthodologique](../notes/exclusions.md) documente les retraits.

| Branche | Démarche et éléments | Journal | Preuves repères |
|---|---|---|---|
| Point de départ | Courriel initial de la cliente, posts sur le somnambulisme, traitement et carburant, premières pistes | J1–9 | P001–004 |
| Entourage | Réponses du voisin, stage, fratrie déclarée, cousin, GIF, abonnements | J10–21 | P002, P007, P045 |
| Famille et premières recherches | Arbre, comptes GitHub, bus, éclipse et historique ; J31–32 rectifiées | J22–34 | P017–019, P022, P031–032, P073–074, P083–084 |
| Alain | Profil, vacances, sorties, abonnés et abonnements | J35–43 | P005–014 |
| Camille | Mastodon, LinkedIn, Facebook, CV et éclipse | J44–54 | P015–035 |
| Marie-Jeanne | Facebook, arbre CAPET, parenté, limites sur Chloé | J57–65 | P055–063, P073, P083–084 |
| Charles | Mastodon, CV, stage, vélo, goûts musicaux, interactions | J66–76, J78–79 | P030, P036–038, P040–054 |
| GitHub et partage OneDrive | Diffs publics, partage accessible sans authentification selon l’enquêteur, lettre d’invalidation et cession prévue | J80–83 | P077, P081–082 |
| Recoupements | Foire, emojis, réaction d’Alain, historique, article métaux, voisin | J84–89 | P001, P031, P074 ; certaines sources URL seules |
| Camille, contexte | Intérêt culturel déclaré | J92 | P015 |
| Comptes secondaires | Instagram Camille, Facebook et Instagram voisin, blog | J93–96 | P070–072, P075–076, P079–080 |
| Voitures | Bluesky, saisie SpiderFoot et comparaison visuelle | J97–100 | P019, P065–069, P075, P078 |
| Fiabilité des sources | Comptes créés après les faits, écartés ; recaptures d'Alain et du voisin | J101–112 | P085–P097 |
| Synthèse Charles | Attribution des pseudonymes, contraste Mastodon / Bluesky | J113–114 | P036, P065–069, P081 |

## Hypothèses et pistes non concluantes

H1 (Charles / jeune du foyer) est la piste la plus probable, H2 (Camille), H3 (Alain), H4 (extérieur) et H5 (Annabelle) restent ouvertes. H6 (vol de carburant) est écartée : sa seule source, rpicard5, est jugée non fiable. L’attribution du compte Bluesky à Charles et le lien entre le véhicule photographié et celui d’Annabelle restent à démontrer. La panne de vélo du 28 juillet ne peut expliquer le trajet publié le 17 juillet. Alain connaît les épisodes de somnambulisme et Jean-Benoît connaît la plainte au plus tard le 7 septembre ; aucun conducteur informé ou identifié n’est établi. Le journal, rubrique « Hypothèses », donne les arguments et limites.

Le questionnaire n’a pas donné de résultat pertinent. J31–32 rectifient une ancienne attribution erronée d’analyse ExifTool.

## Modifier les cartes

Avec Graphviz installé : `dot -Tsvg mindmap.dot -o mindmap.svg` et `dot -Tsvg chaines.dot -o chaines.svg` depuis ce dossier. Les PNG peuvent être régénérés avec `dot -Tpng -Gdpi=140`.
