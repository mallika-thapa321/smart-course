from flask import Flask, render_template

app = Flask(__name__)

# 1️⃣ Courses data with full content
courses = [
    {
        "id": 1,
        "name": "Python Programming",
        "image": "python.jpg", 
        "details": "Learn Python from scratch with hands-on projects.",
        "content": """
What is Python?
Python is a popular programming language. It was created by Guido van Rossum and released in 1991. 
It is used for web development (server-side), software development, mathematics, and system scripting.

What can Python do?
Python can be used on a server to create web applications. 
It can be used alongside software to create workflows. 
Python can connect to database systems and can also read and modify files. 
It can handle big data and perform complex mathematics. 
Python can be used for rapid prototyping, or for production-ready software development.

Why Python?
Python works on different platforms (Windows, Mac, Linux, Raspberry Pi, etc). 
It has a simple syntax similar to the English language. 
Python's syntax allows developers to write programs with fewer lines than some other programming languages. 
Python runs on an interpreter system, meaning code can be executed as soon as it is written, allowing very quick prototyping. 
Python can be treated in a procedural way, an object-oriented way, or a functional way.

Good to know
The most recent major version of Python is Python 3, which we shall be using in this tutorial. 
Python can be written in a text editor or in an Integrated Development Environment (IDE) such as Thonny, Pycharm, Netbeans, or Eclipse, which are particularly useful when managing larger collections of Python files.

Python Syntax compared to other programming languages
Python was designed for readability and has similarities to the English language with influence from mathematics. 
Python uses new lines to complete a command, unlike other programming languages which often use semicolons or parentheses. 
Python relies on indentation, using whitespace to define scope, such as the scope of loops, functions, and classes. 
Other programming languages often use curly-brackets for this purpose.
"""
    },
    {
        "id": 2,
        "name": "Web Development",
        "image": "web.jpg",
        "details": "HTML, CSS, JavaScript, and frameworks to build modern websites.",
        "content": """
Web development is the work involved in developing a website for the Internet (World Wide Web) or an intranet (a private network).[1] Web development can range from developing a simple single static page of plain text to complex web applications, electronic businesses, and social network services. A more comprehensive list of tasks to which Web development commonly refers, may include Web engineering, Web design, Web content development, client liaison, client-side/server-side scripting, Web server and network security configuration, and e-commerce development. Among Web professionals, "Web development" usually refers to the main non-design aspects of building Web sites: writing markup and coding.[2] Web development may use content management systems (CMS) to make content changes easier and available with basic technical skills. For larger organizations and businesses, Web development teams can consist of hundreds of people (Web developers) and follow standard methods like Agile methodologies while developing Web sites.[1] Smaller organizations may only require a single permanent or contracting developer, or secondary assignment to related job positions such as a graphic designer or information systems technician. Web development may be a collaborative effort between departments rather than the domain of a designated department. There are three kinds of Web developer specialization: front-end developer, back-end developer, and full-stack developer.[3] Front-end developers are responsible for behavior and visuals that run in the user browser, while back-end developers deal with the servers.[4] Since the commercialization of the Web, the industry has boomed and has become one of the most used technologies ever.
"""
    },
    {
        "id": 3,
        "name": "Artificial Intelligence",
        "image": "ai.jpg",
        "details": "Machine learning, AI concepts, and neural networks.",
        "content": """
Definition:
Artificial Intelligence is a branch of computer science focused on creating machines or software that can perform tasks that typically require human intelligence. These tasks include learning, reasoning, problem-solving, understanding natural language, and perception.

Key Components:

Machine Learning (ML): Enables systems to learn from data and improve performance over time without explicit programming.
Example: Netflix recommending movies based on your viewing history.

Deep Learning: A subset of ML using neural networks with many layers to analyze complex data like images, speech, or text.
Example: Self-driving cars identifying pedestrians and traffic signs.

Natural Language Processing (NLP): Allows machines to understand, interpret, and respond in human language.
Example: ChatGPT, Siri, Google Translate.

Computer Vision: Enables machines to interpret and process visual information from the world.
Example: Facial recognition in security systems.

Robotics: Integrates AI to perform physical tasks autonomously.
Example: Robotic vacuum cleaners or industrial robots.

Applications:

Healthcare: Diagnosing diseases, predicting patient outcomes.

Finance: Fraud detection, stock market predictions.

Transportation: Autonomous vehicles, traffic optimization.

Everyday Life: Virtual assistants, smart home devices.

Future Trend:
AI is evolving towards general intelligence, where machines can reason across multiple domains, not just perform narrow tasks.
"""
    },
    {
        "id": 4,
        "name": "Networking",
        "image": "networking.jpg",
        "details": "Networking fundamentals, protocols, and security basics.",
        "content": """
Definition:
Networking is the practice of connecting computers, devices, and systems to share resources, data, and services.

Key Components:

Network Devices: Routers, switches, hubs, access points.

Network Topologies: Star, mesh, bus, ring.

Protocols: Rules that govern data transmission.
Example: TCP/IP, HTTP, FTP.

IP Addressing: Unique identifiers for devices to communicate on a network.

Types of Networks:

LAN (Local Area Network): Within a small area like a home or office.

WAN (Wide Area Network): Covers large areas like cities or countries (e.g., the Internet).

MAN (Metropolitan Area Network): Network across a city.

PAN (Personal Area Network): For personal devices, e.g., Bluetooth connections.

Applications:

Internet access and email communication.

Cloud computing and remote work solutions.

Enterprise networks for business operations.

Trends:
Modern networking includes software-defined networking (SDN), cloud networking, and 5G wireless technology for faster and more secure connectivity.
"""
    },
    {
        "id": 5,
        "name": "Cybersecurity",
        "image": "cybersecurity.jpg",
        "details": "Protect systems and data, learn ethical hacking basics.",
        "content": """
Definition:
Cybersecurity is the practice of protecting systems, networks, and data from digital attacks, theft, or unauthorized access.

Key Concepts:

Confidentiality: Ensuring data is accessed only by authorized individuals.

Integrity: Maintaining accuracy and trustworthiness of data.

Availability: Ensuring systems and data are accessible when needed.

Authentication & Authorization: Verifying user identity and granting appropriate access.

Types of Threats:

Malware: Viruses, worms, ransomware that damage systems.

Phishing: Fraudulent attempts to steal sensitive information.

DDoS Attacks: Overloading servers to make services unavailable.

Insider Threats: Employees or insiders misusing access.

Security Measures:

Firewalls and intrusion detection systems (IDS).

Encryption for sensitive data.

Regular software updates and patches.

Multi-factor authentication (MFA).

Applications:

Protecting financial data in banks.

Securing government and military information.

Protecting personal data on social media and cloud services.

Trend:
With the rise of AI and IoT, cybersecurity now integrates AI-driven threat detection and predictive analytics.
"""
    },
    {
        "id": 6,
        "name": "Database Management",
        "image": "databases.jpg",
        "details": "SQL, NoSQL, and database design principles.",
        "content": """
Definition:
A Database Management System is software that allows users to define, create, manage, and control access to databases. It helps organize data efficiently and retrieve it whenever needed.

Types of Databases:

Relational Databases (RDBMS): Data is organized in tables with rows and columns. Uses SQL for queries.
Example: MySQL, PostgreSQL, Oracle.

NoSQL Databases: For unstructured or semi-structured data like documents, key-value pairs, graphs.
Example: MongoDB, Redis, Cassandra.

NewSQL Databases: Combines RDBMS features with scalability of NoSQL.
Example: Google Spanner.

Key Components:

Database Engine: Core service for storing, processing, and securing data.

Database Schema: Structure defining tables, fields, relationships.

Query Language: For interacting with data (SQL for RDBMS, different APIs for NoSQL).

Applications:

Banking systems for transactions.

E-commerce websites for product inventory.

Healthcare systems for patient records.

Importance:
DBMS ensures data integrity, security, and efficient access, making it a backbone for most software applications today.
"""
    }
]

# 2️⃣ Routes
@app.route('/')
def home():
    return render_template('home.html', courses=courses)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/course/<int:course_id>')
def course_detail(course_id):
    course = next((c for c in courses if c["id"] == course_id), None)
    if course:
        return render_template('course.html', course=course)
    return "Course not found", 404

# 3️⃣ Run the app
if __name__ == '__main__':
    app.run(debug=True)