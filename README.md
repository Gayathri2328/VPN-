# Secure Client-Server Communication System (VPN Concept)

A Python-based mini project that simulates a **VPN-style secure communication channel** between a client and a server using **socket programming** and **symmetric encryption (Fernet/AES)**.

## 🔍 Overview

This project demonstrates how data can be transmitted securely over a network by establishing a client-server connection and encrypting every message before it leaves the sender, then decrypting it on arrival. It models the core principle behind VPNs: **creating a secure, encrypted tunnel for data exchange.**

## ⚙️ Features

- **Client-Server Architecture** using Python's `socket` module (TCP/IP)
- **Two-Way Communication** — client sends a message, server processes and replies
- **End-to-End Encryption** using the `cryptography` library's Fernet symmetric encryption (AES-based)
- **Real-time message exchange** with encrypted data visible only as ciphertext over the network, decrypted only by the intended party holding the key

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** `socket` (built-in), `cryptography` (Fernet)
- **Environment:** Linux (Ubuntu), Python virtual environment (`venv`)

## 📂 Project Structure
