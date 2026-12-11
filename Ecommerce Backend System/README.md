# E-Commerce Backend Management System

A professional SQL-based E-Commerce Backend Management System designed to manage the core backend operations of an online shopping platform.

The system manages products, customers, orders, inventory, shipping, payments, and business reports through a structured Python CLI application backed by PostgreSQL.

---

## 📌 Project Overview

The E-Commerce Backend Management System is designed to streamline the backend operations of an e-commerce business.

The system provides functionality for:

- Product and inventory management
- Customer management
- Order management
- Shipping management
- Payment management
- Business reporting
- Inventory monitoring
- Customer purchase tracking
- Sales analysis

The application follows a layered architecture where database models, validation schemas, business services, and CLI interfaces are separated from each other.

---

## 🎯 Project Objectives

The main objectives of this project are:

1. Efficiently manage product inventory.
2. Maintain customer information.
3. Process and manage customer orders.
4. Track order shipping information.
5. Manage payment records.
6. Monitor inventory levels.
7. Generate useful business reports.
8. Maintain clean separation between application layers.
9. Provide an easy-to-use command-line interface.
10. Build a realistic backend database system similar to a real-world e-commerce application.

---

# 🏗️ System Architecture

The project follows a layered architecture:

```text
                    CLI APPLICATION
                           │
                           ▼
                       SERVICES
                           │
                           ▼
                        SCHEMAS
                           │
                           ▼
                         MODELS
                           │
                           ▼
                       DATABASE
                           │
                           ▼
                       PostgreSQL