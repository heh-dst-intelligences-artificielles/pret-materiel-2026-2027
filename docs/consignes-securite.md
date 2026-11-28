# Consignes de sécurité et bon usage du matériel

Consignes du labo d'électronique et d'informatique embarquée, à lire avant le premier emprunt.
Version du 7 septembre 2026.

Ces consignes protègent les personnes d'abord, le matériel ensuite.
Elles valent au labo comme à la maison : le matériel emprunté reste sous la responsabilité de la personne qui l'a emprunté (article 2 du règlement de prêt).

## Avant de brancher quoi que ce soit

Travaillez sur une table dégagée, sèche et non conductrice.
Une boisson posée à côté d'une carte alimentée est la première cause de casse constatée au comptoir l'an dernier.

Vérifiez le câblage hors tension, avant de brancher l'alimentation ou le câble USB.
Une erreur de câblage se corrige en quelques secondes quand rien n'est alimenté ; sous tension, elle peut détruire la carte, le capteur et parfois le port USB de l'ordinateur.

Gardez une trace de votre montage : une photo ou un schéma suffit.
En cas de problème, l'équipe du labo vous demandera comment le montage était câblé.

## Électricité statique

Les cartes et les capteurs sont sensibles aux décharges d'électricité statique, invisibles mais suffisantes pour endommager un composant.
Touchez un objet métallique relié à la terre avant de manipuler une carte, surtout en hiver et sur un sol en moquette.
Tenez les cartes par les bords, sans toucher les composants ni les broches.

Rangez les cartes dans leur sachet antistatique, jamais en vrac dans un sac avec des clés ou des pièces de monnaie.

## Alimentations

Une carte Arduino alimentée par le câble USB n'a besoin d'aucune autre alimentation pour les petits montages.
Pour les moteurs, les bandes de LED ou tout montage qui consomme davantage, utilisez une alimentation séparée et reliez les masses.

L'alimentation de laboratoire 30 V se règle toujours avant d'être reliée au montage :

1. réglez la tension sur la valeur voulue, sortie désactivée ;
2. réglez la limite de courant sur une valeur basse, par exemple 100 mA ;
3. reliez le montage, en respectant la polarité ;
4. activez la sortie et surveillez l'affichage du courant.

Elle délivre assez de tension pour détruire une carte Arduino en une fraction de seconde.
C'est pourquoi elle ne se prête que pour trois jours, comme tous les outils, et uniquement aux personnes qui ont suivi la séance d'initiation au labo.

## Fer à souder

Le fer à souder atteint plus de 300 °C.
Posez-le toujours sur son support, jamais sur la table.
Ne le laissez jamais allumé sans surveillance, même pour quelques minutes.

Soudez dans une pièce aérée et ne respirez pas les fumées.
Lavez-vous les mains après avoir manipulé de la soudure.

Après usage, débranchez-le et laissez-le refroidir sur son support avant de le ranger.
Il reste brulant plusieurs minutes après avoir été débranché.

Souder sur une carte empruntée demande l'accord du ou de la responsable du labo.
Sans cet accord, la carte est traitée comme abimée à son retour.

## Batteries

Les batteries lithium (LiPo, Li-ion) se rechargent uniquement avec le chargeur prévu, sur une surface qui ne brule pas, et jamais sans surveillance.
Une batterie gonflée, percée ou qui chauffe anormalement ne doit plus être utilisée.
La procédure en cas de casse explique quoi en faire.

Le labo ne prête pas de batteries lithium : celles que vous utilisez avec le matériel emprunté sont les vôtres, mais un incident causé par l'une d'elles sur une carte du labo reste une casse.

## Moteurs et pièces mobiles

Un moteur peut démarrer dès que la carte est alimentée, si le programme précédent est toujours chargé.
Fixez le moteur avant d'alimenter le montage, et gardez les doigts, les cheveux et les câbles loin des pièces qui tournent.

Le banc moteurs du labo (matériel à statut particulier, voir l'annexe 1 du règlement) a un bouton d'arrêt d'urgence rouge.
Repérez-le avant chaque utilisation.

## Multimètre

Vérifiez le calibre avant chaque mesure.
Une mesure de tension faite avec le multimètre réglé sur l'ampèremètre provoque un court-circuit, qui peut faire fondre le fusible interne ou abimer l'appareil.

Ne mesurez jamais la tension du réseau électrique (230 V) avec le multimètre du labo : il n'est pas prévu pour cela, et les montages des cours n'en ont jamais besoin.

## Rangement et transport

Transportez le matériel dans la boite ou le sachet fourni par le comptoir.
Ne pliez pas les broches des capteurs, et ne tirez pas sur les câbles pour les débrancher.

Avant de rendre une carte, retirez les fils de prototypage et chargez un programme vide si vous en avez le temps : le prochain emprunt commencera ainsi sans surprise.

## En cas d'incident

En cas de fumée, de flamme ou d'odeur de brulé, coupez l'alimentation si vous pouvez le faire sans danger, éloignez-vous et prévenez le comptoir ou le secrétariat.
N'utilisez jamais d'eau sur un appareil électrique alimenté.

En cas de blessure, même légère, rendez-vous au secrétariat, qui dispose d'une trousse de premiers secours.

Tout incident qui touche le matériel du labo se déclare ensuite selon la procédure en cas de casse ou de perte.

## Séance d'initiation au labo

Une séance d'initiation d'une heure est organisée au début de chaque quadrimestre.
Elle présente ces consignes, le banc moteurs, la station de soudage à air chaud et l'alimentation de laboratoire.

La séance est obligatoire pour emprunter un outil ou utiliser le matériel à statut particulier.
Elle est conseillée à toute personne qui emprunte une carte pour la première fois.
Les dates sont publiées sur Moodle.
