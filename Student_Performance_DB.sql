-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: student_performance_db
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `student_records`
--

DROP TABLE IF EXISTS `student_records`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `student_records` (
  `student_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL,
  `roll_num` varchar(3) NOT NULL,
  `course` varchar(10) DEFAULT NULL,
  `current_year` varchar(20) DEFAULT NULL,
  `study_hours` int DEFAULT NULL,
  `attempt1_marks` float DEFAULT NULL,
  `attempt4_marks` float DEFAULT NULL,
  `attempt8_marks` float DEFAULT NULL,
  `attempt12_marks` float DEFAULT NULL,
  `attempt16_marks` float DEFAULT NULL,
  `attempt20_marks` float DEFAULT NULL,
  `result` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`student_id`),
  UNIQUE KEY `roll_num` (`roll_num`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `student_records`
--

LOCK TABLES `student_records` WRITE;
/*!40000 ALTER TABLE `student_records` DISABLE KEYS */;
INSERT INTO `student_records` VALUES (1,'Riya Patel','101','BCA','TY',6,18,24,38,43,35,47,'Pass'),(2,'Karan Patil','102','BCA','TY',5,32,35,38,40,42,44,'Pass'),(3,'Pranesh Thakur','103','BCA','TY',3,18,22,25,28,30,32,'Fail'),(4,'Vikram Patil','104','BCA','TY',6,28,32,35,38,40,43,'Pass'),(5,'Priyanshi Salunkhe','105','BCA','TY',7,35,37,39,42,44,46,'Pass'),(6,'Yash Dorik','106','BCA','TY',4,20,24,27,29,31,34,'Fail'),(7,'Kushal Rajput','107','BCA','TY',8,38,40,42,44,47,48,'Pass'),(8,'Shivansh Pardeshi','108','BCA','TY',2,15,19,23,26,31,38,'Fail'),(9,'Rashi Patel','109','BCA','TY',5,30,21,33,39,42,45,'Pass'),(10,'Prerna Pagare','110','BCA','TY',6,30,33,36,39,43,45,'Pass');
/*!40000 ALTER TABLE `student_records` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-24  0:34:46
