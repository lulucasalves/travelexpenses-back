-- MySQL dump 10.13  Distrib 8.0.41, for Win64 (x86_64)
--
-- Host:     Database: mydatabase
-- ------------------------------------------------------
-- Server version	8.0.42

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `currencies`
--

DROP TABLE IF EXISTS `currencies`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `currencies` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(120) NOT NULL,
  `symbol` varchar(120) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `currencies`
--

LOCK TABLES `currencies` WRITE;
/*!40000 ALTER TABLE `currencies` DISABLE KEYS */;
INSERT INTO `currencies` VALUES (1,'BRL','R$'),(2,'EUR','€'),(3,'GBP','£'),(4,'USD','$'),(5,'JPY','¥'),(6,'AUD','A$'),(7,'CAD','C$'),(8,'CHF','CHF'),(9,'CNY','¥'),(10,'INR','₹'),(11,'ARS','$'),(12,'CLP','$'),(13,'COP','$'),(14,'MXN','$'),(15,'PEN','S/'),(16,'UYU','$U'),(17,'VEF','Bs'),(18,'BOB','Bs'),(19,'PYG','₲'),(20,'CRC','₡'),(21,'DOP','RD$'),(22,'GTQ','Q'),(23,'HNL','L'),(24,'NIO','C$'),(25,'PAB','B/.');
/*!40000 ALTER TABLE `currencies` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `currencies_compare`
--

DROP TABLE IF EXISTS `currencies_compare`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `currencies_compare` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `currency1` varchar(120) NOT NULL,
  `currency2` varchar(120) NOT NULL,
  `rate` float NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `id` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `currencies_compare`
--

LOCK TABLES `currencies_compare` WRITE;
/*!40000 ALTER TABLE `currencies_compare` DISABLE KEYS */;
/*!40000 ALTER TABLE `currencies_compare` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `expense_types`
--

DROP TABLE IF EXISTS `expense_types`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `expense_types` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL,
  `color` varchar(50) NOT NULL,
  `code` varchar(50) NOT NULL,
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `expense_types`
--

LOCK TABLES `expense_types` WRITE;
/*!40000 ALTER TABLE `expense_types` DISABLE KEYS */;
INSERT INTO `expense_types` VALUES (1,'Accommodation','#FF5733','accommodation','2025-09-03 21:17:05','2025-09-03 21:17:05'),(2,'Transportation','#33C1FF','transportation','2025-09-03 21:17:05','2025-09-03 21:17:05'),(3,'Food','#33FF57','food','2025-09-03 21:17:05','2025-09-03 21:17:05'),(4,'Entertainment','#FF33A1','entertainment','2025-09-03 21:17:05','2025-09-03 21:17:05'),(5,'Souvenirs','#FFC300','souvenirs','2025-09-03 21:17:05','2025-09-03 21:17:05'),(6,'Insurance','#8D33FF','insurance','2025-09-03 21:17:05','2025-09-03 21:17:05'),(7,'Flights','#FF6F33','flights','2025-09-03 21:17:05','2025-09-03 21:17:05'),(8,'Tours & Activities','#33FFF0','tours_activities','2025-09-03 21:17:05','2025-09-03 21:17:05'),(9,'Local SIM/Internet','#FF33FF','local_internet','2025-09-03 21:17:05','2025-09-03 21:17:05'),(10,'Public Transport','#33FFAA','public_transport','2025-09-03 21:17:05','2025-09-03 21:17:05'),(11,'Taxi/Rideshare','#FF9933','taxi_rideshare','2025-09-03 21:17:05','2025-09-03 21:17:05'),(12,'Car Rental','#3366FF','car_rental','2025-09-03 21:17:05','2025-09-03 21:17:05'),(13,'Fuel','#FF3333','fuel','2025-09-03 21:17:05','2025-09-03 21:17:05'),(14,'Visa & Entry Fees','#33CCFF','visa_fees','2025-09-03 21:17:05','2025-09-03 21:17:05'),(15,'Tips & Gratuities','#FFCC33','tips','2025-09-03 21:17:05','2025-09-03 21:17:05'),(16,'Medical & Pharmacy','#33FFCC','medical','2025-09-03 21:17:05','2025-09-03 21:17:05'),(17,'Laundry','#CC33FF','laundry','2025-09-03 21:17:05','2025-09-03 21:17:05'),(18,'Emergency','#FF6666','emergency','2025-09-03 21:17:05','2025-09-03 21:17:05'),(19,'Guides & Excursions','#33FF99','guides_excursions','2025-09-03 21:17:05','2025-09-03 21:17:05'),(20,'Events & Shows','#FF33CC','events_shows','2025-09-03 21:17:05','2025-09-03 21:17:05');
/*!40000 ALTER TABLE `expense_types` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `expenses`
--

DROP TABLE IF EXISTS `expenses`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `expenses` (
  `id` int NOT NULL AUTO_INCREMENT,
  `amount` float NOT NULL,
  `date` datetime NOT NULL,
  `description` varchar(120) NOT NULL,
  `travel_id` int NOT NULL,
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `fk_expenses_travel` (`travel_id`),
  CONSTRAINT `fk_expenses_travel` FOREIGN KEY (`travel_id`) REFERENCES `travels` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `expenses`
--

LOCK TABLES `expenses` WRITE;
/*!40000 ALTER TABLE `expenses` DISABLE KEYS */;
/*!40000 ALTER TABLE `expenses` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `travels`
--

DROP TABLE IF EXISTS `travels`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `travels` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(120) NOT NULL,
  `start_date` datetime NOT NULL,
  `end_date` datetime NOT NULL,
  `budget` float NOT NULL,
  `currency` int NOT NULL,
  `user_id` int NOT NULL,
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `fk_travels_currency` (`currency`),
  KEY `fk_travels_user` (`user_id`),
  CONSTRAINT `fk_travels_currency` FOREIGN KEY (`currency`) REFERENCES `currencies` (`id`),
  CONSTRAINT `fk_travels_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `travels`
--

LOCK TABLES `travels` WRITE;
/*!40000 ALTER TABLE `travels` DISABLE KEYS */;
/*!40000 ALTER TABLE `travels` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `email` varchar(120) NOT NULL,
  `password` varchar(120) NOT NULL,
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `main_currency` int DEFAULT '1',
  `recuperate_password_expires_at` datetime DEFAULT NULL,
  `recuperate_password_token` varchar(32) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`),
  KEY `fk_main_currency` (`main_currency`),
  CONSTRAINT `fk_main_currency` FOREIGN KEY (`main_currency`) REFERENCES `currencies` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping routines for database 'mydatabase'
--
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-09-04 18:59:19
