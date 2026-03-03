SELECT COUNT(*) AS etudiants_mineurs
FROM etudiant
WHERE age < 18;

SELECT COUNT(*) AS etudiants_majeurs
FROM etudiant
WHERE age >= 18;
