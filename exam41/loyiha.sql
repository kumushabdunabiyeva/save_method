CREATE DATABASE IF NOT EXISTS exam5;
USE exam5;
CREATE TABLE mahsulotlar(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nomi VARCHAR(50) NOT NULL,
    kategoriya VARCHAR(50) NOT NULL,
    narxi DECIMAL(10,3) NOT NULL,
    soni INT NOT NULL
);
INSERT INTO mahsulotlar(nomi,kategoriya,narxi,soni)
    VALUES
    ("Noutbuk","Texnika",7500000,5),
    ("Sichqoncha","Aksessuar",150000,20),
    ("Klaviatura","Aksessuar",250000,12),
    ("Monitor","Texnika",2200000,8),
    ("Printer","Texnika",1800000,3),
    ("Quloqchin","Aksessuar",300000,15);

SELECT * FROM mahsulotlar WHERE narxi>1000000;
SELECT * FROM mahsulotlar ORDER BY narxi DESC;
SELECT * FROM mahsulotlar WHERE kategoriya ="Texnika";
SELECT * FROM mahsulotlar ORDER BY narxi DESC LIMIT 1;
SELECT COUNT(*) AS mahsulotlar_soni ,SUM(soni) AS sonlar_yigindisi FROM mahsulotlar;
SELECT COUNT(*) AS mahsulotlar_soni ,AVG(narxi) AS orta_qiymat FROM mahsulotlar;
UPDATE mahsulotlar SET narxi=20000 WHERE soni>5 ;
DELETE FROM mahsulotlar WHERE nomi="Sichqoncha";
SELECT kategoriya, COUNT(kategoriya) AS soni
FROM mahsulotlar
GROUP BY kategoriya;



