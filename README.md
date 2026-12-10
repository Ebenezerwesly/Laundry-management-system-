# **Laundry Management System – Project Documentation**

## **1. Project Description**

The **Laundry Management System** is a software application developed using Java to automate and simplify the daily activities of a laundry business. The main objective of this project is to manage customer information, laundry orders, different laundry services, payments, and order status efficiently. The system reduces manual paperwork and makes the management process faster, easier, and more accurate.

The administrator can add and manage customer details, create laundry orders, select services such as washing, ironing, and dry cleaning, calculate the total amount, and update order status. The system uses a MySQL database to store and retrieve information securely. It provides an organized way to handle laundry operations and improves customer service.

## **2. System Architecture**

The system follows a **three-tier architecture**, which separates the application into three major layers.

## **System Architecture Diagram**

**Presentation Layer**

User Interface – Java / HTML / CSS

Customer and Admin Interaction

**Application Layer**

Java Backend / Business Logic

Order Processing, Service Calculation, Payment Management

**Database Layer**

MySQL Database

Customer, Orders, Services and Payment Records

Data flows between the user interface, Java application and MySQL database.

### **Explanation of Architecture**

1. **Presentation Layer:** Provides the user interface through which the administrator or customer interacts with the system.
2. **Application Layer:** Java handles the business logic, processes laundry orders, calculates bills, and manages system operations.
3. **Database Layer:** MySQL stores customer information, order details, service information, and payment records.

## **3. System Design**

System design explains how different modules work together to complete the laundry management process.

**Main modules:**

| Module              | Function                                  |
| ------------------- | ----------------------------------------- |
| Login Management    | Provides authorized access                |
| Customer Management | Maintains customer details                |
| Order Management    | Creates and manages laundry orders        |
| Service Management  | Handles washing, ironing and dry cleaning |
| Payment Management  | Calculates and records payments           |
| Order Tracking      | Updates order processing status           |

### **System Workflow**

**Start**

**Admin Login**

**Manage Customer Details**

**Select Laundry Service**

**Create Laundry Order**

**Calculate Total Amount**

**Process Payment**

**Update Order Status**

**Complete Order**

**End**

## **4. Software Requirements**

| Software              | Purpose                                |
| --------------------- | -------------------------------------- |
| Operating System      | Windows 10/11                          |
| Programming Language  | Java                                   |
| Frontend              | HTML, CSS, JavaScript (if implemented) |
| Backend               | Java                                   |
| Database              | MySQL                                  |
| IDE                   | NetBeans / Eclipse / IntelliJ IDEA     |
| Database Connectivity | JDBC                                   |
| Browser               | Google Chrome                          |

## **5. Hardware Requirements**

| Hardware  | Minimum Requirement               |
| --------- | --------------------------------- |
| Processor | Intel Core i3 or equivalent       |
| RAM       | 4 GB                              |
| Hard Disk | 500 GB                            |
| Monitor   | Standard display                  |
| Keyboard  | Standard keyboard                 |
| Mouse     | Standard mouse                    |
| Network   | Internet connection (if required) |

## **6. Advantages of the System**

1. Reduces manual paperwork.
2. Provides easy customer management.
3. Maintains accurate laundry order records.
4. Simplifies payment calculations.
5. Improves order tracking.
6. Saves time and increases productivity.

## **7. Conclusion**

The Laundry Management System is designed to make laundry business operations simple, efficient, and organized. It manages customer details, laundry orders, services, and payments through a centralized application. By using Java and MySQL, the system provides an effective solution for reducing manual work and improving overall business management.

**Note:** The architecture and technologies above are a documentation template. Keep only the technologies and modules that are actually implemented in your project.
