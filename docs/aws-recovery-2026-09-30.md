# Remise en service AWS — 30 septembre 2026

## Résultat vérifié

Site : https://aeropath.ultizion.com

- HTTPS accepté par le client avec vérification normale du certificat.
- Accueil : HTTP 200 ; fichiers JavaScript et CSS référencés : HTTP 200.
- `/health` : HTTP 200, `{"status":"ok"}`.
- HTTP redirige vers HTTPS (301).
- Nginx, API et PostgreSQL en fonctionnement. Le parcours authentifié n'a pas été testé.

## Diagnostic et interventions

L'instance `Aeropath-Server`, région `eu-north-1`, utilise un type `t3.micro` et un disque de 8 Gio. Le système dispose d'environ 909 Mio de mémoire et d'aucun swap. Le disque racine était plein et le certificat Let's Encrypt avait expiré le 28 août 2026. L'API répondait encore avant intervention, en contournant temporairement la vérification TLS pour le diagnostic seulement.

Le nettoyage du cache APT a rendu environ 560 Mio disponibles. ClickHouse échouait auparavant avec une erreur de montage faute d'espace. Sa relance a été suivie d'une indisponibilité SSH et HTTP ; l'insuffisance de ressources est suspectée, sans attribution exclusive démontrée. Les métriques CloudWatch montraient aussi un solde de crédits CPU nul.

Une demande de redémarrage EC2 a rétabli l'accès. ClickHouse a été arrêté pour préserver les ressources pendant la récupération. Le certificat a ensuite été renouvelé et Nginx relancé avec succès. La suppression des anciennes images Docker sans référence, âgées de plus de sept jours, a complété le nettoyage. Contrôle final : environ 714 Mio libres sur la partition racine, occupée à 90 %.

Les volumes de données n'ont pas été supprimés. Aucun déploiement du code local ni import des nouvelles leçons n'a été effectué pendant cette intervention.

## Certificat et automatisation

Le certificat servi expire le **28 décembre 2026 à 22:16:56 UTC**. La configuration Certbot existante utilise l'authentification `standalone` ; il faut donc libérer le port 80 pendant sa validation.

Trois scripts ont été installés sur la VM :

- `/etc/letsencrypt/renewal-hooks/pre/aeropath-nginx-stop` : mémorise si Nginx fonctionne et l'arrête avant le renouvellement.
- `/etc/letsencrypt/renewal-hooks/deploy/aeropath-certificate` : vérifie la validité et la correspondance de la clé, puis installe le certificat et la clé dans `/opt/aeropath/ssl/` pour la seule lignée AeroPath.
- `/etc/letsencrypt/renewal-hooks/post/aeropath-nginx-start` : redémarre Nginx s'il a été arrêté par le premier script.

Le minuteur `certbot.timer` est actif et activé au démarrage. Les trois hooks ont été exécutés avec succès lors du renouvellement réel. Cette méthode implique une courte interruption du service web pendant les renouvellements. Les scripts sont sur la VM, hors du dépôt applicatif.

Sauvegarde préalable des anciens fichiers TLS et de la configuration de renouvellement : `/var/backups/aeropath-tls-20260930/`, accessible uniquement à root.

## État restant à traiter

**ClickHouse reste arrêté.** Les analyses qui en dépendent ne sont donc pas garanties ; le contrôle de santé de l'API ne valide pas leur disponibilité. Sa remise en service doit être précédée d'une vérification des ressources et des limites mémoire, plutôt qu'une nouvelle relance sans limite. Le disque reste fortement occupé et les crédits CPU étaient épuisés. Aucun changement payant de taille d'instance ou de volume n'a été effectué.

La clé SSH fournie n'a pas été affichée ni modifiée. Une copie temporaire à accès restreint a servi à la connexion puis a été supprimée.
