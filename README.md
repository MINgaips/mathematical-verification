# Mathematical Verification / Vérification mathématique

[![Verify Lean](https://github.com/MINgaips/mathematical-verification/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/MINgaips/mathematical-verification/actions/workflows/verify.yml)

[English](#english) | [Français](#français)

## Quick demo / Démo rapide

This [Lean 4 example](Verification.lean) checks that `3/4 + 1/4 = 1` using exact rational arithmetic with Mathlib.

Cet [exemple Lean 4](Verification.lean) vérifie que `3/4 + 1/4 = 1` avec les rationnels exacts de Mathlib.

```lean
theorem rational_smoke : (3 : ℚ) / 4 + 1 / 4 = 1 := by
  norm_num
```

After [setting up the project](#getting-started), run this command to check the examples and list the axioms they use.

Après [avoir installé le projet](#pour-commencer), lancez cette commande pour vérifier les exemples et afficher les axiomes qu’ils utilisent.

```sh
lake env lean Verification.lean
```

The output includes this line for the rational example. / La sortie contient cette ligne pour l’exemple sur les rationnels.

```text
'rational_smoke' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## English

This project started from a simple question: how can we check a mathematical answer instead of merely trusting it?

The aim is to bring formal proofs, symbolic calculations and independent reasoning into a reproducible verification workflow. The current version uses Lean 4 and Mathlib to check small, public mathematical examples automatically.

### Getting started

Install Elan from https://github.com/leanprover/elan, then run these commands from the repository root:

```sh
lake update
lake exe cache get
lake build
lake env lean Verification.lean
```

Read [the verification protocol](PROTOCOL.md) and [the security policy](SECURITY.md) before adding a proof. GitHub Actions runs the public examples automatically.

### What works today

Lean compilation and basic axiom checks. Symbolic computation and independent AI orchestration are planned, not implemented. A successful formal proof establishes the encoded theorem under its stated assumptions; it does not prove that the formal statement matches an informal question.

This public repository is for the engine and synthetic examples only. Keep unpublished mathematics and credentials elsewhere.

## Français

Ce projet part d'une question simple : comment vérifier une réponse mathématique plutôt que de lui faire confiance ?

L'objectif est de réunir les preuves formelles, le calcul symbolique et le raisonnement indépendant dans une démarche reproductible. La version actuelle utilise Lean 4 et Mathlib pour vérifier automatiquement de petits exemples mathématiques publics.

### Pour commencer

Installez Elan depuis https://github.com/leanprover/elan, puis exécutez les commandes indiquées dans la section anglaise, à la racine du dépôt.

Consultez le [protocole de vérification](PROTOCOL.md) et la [politique de sécurité](SECURITY.md) avant d'ajouter une preuve.

### État du projet

La compilation Lean et les premiers contrôles d'axiomes sont disponibles. Le calcul symbolique et la coordination de plusieurs IA restent à développer. Une preuve formelle valide l'énoncé effectivement encodé, sous ses hypothèses ; la correspondance avec le problème initial doit être contrôlée séparément.

Ce dépôt public contient uniquement le moteur et des exemples génériques. Les recherches inédites et les identifiants doivent rester en dehors de ce dépôt.

## Review / Audit

See [review checklists](reviews/CHECKLISTS.md). / Voir les [grilles de contrôle](reviews/CHECKLISTS.md).
