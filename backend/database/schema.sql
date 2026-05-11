CREATE DATABASE IF NOT EXISTS forex_ai_platform;
USE forex_ai_platform;

CREATE TABLE IF NOT EXISTS users (
  user_id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(100) NOT NULL,
  email VARCHAR(150) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role ENUM('trader', 'admin') DEFAULT 'trader',
  mfa_secret VARCHAR(64),
  is_active TINYINT DEFAULT 1,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS trades (
  trade_id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  currency_pair VARCHAR(20) NOT NULL,
  trade_type ENUM('buy', 'sell') NOT NULL,
  amount DECIMAL(15,6) NOT NULL,
  price DECIMAL(15,6) NOT NULL,
  status ENUM('pending', 'approved', 'rejected') DEFAULT 'pending',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS predictions (
  prediction_id INT AUTO_INCREMENT PRIMARY KEY,
  currency_pair VARCHAR(20) NOT NULL,
  predicted_price DECIMAL(15,6) NOT NULL,
  signal ENUM('buy', 'sell', 'hold') NOT NULL,
  confidence_score DECIMAL(5,2) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS fraud_alerts (
  alert_id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT,
  activity VARCHAR(255) NOT NULL,
  risk_level ENUM('low', 'medium', 'high') DEFAULT 'medium',
  status ENUM('open', 'resolved') DEFAULT 'open',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS audit_logs (
  log_id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT,
  activity VARCHAR(255) NOT NULL,
  ip_address VARCHAR(50),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE SET NULL
);
