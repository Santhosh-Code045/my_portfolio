"""
Portfolio Website for Santhosh Chidipothu
Built with Flask (Python)
"""
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

PORTFOLIO = {
    "name": "Santhosh Chidipothu",
    "title": "Robotics & AI Engineer",
    "tagline": "Crafting intelligent machines that bridge the gap between software and the physical world.",
    "email": "santhoshchidipothu4@gmail.com",
    "about": (
        "I'm a passionate Robotics & AI engineering student at Dayananda Sagar College of Engineering, "
        "Bangalore. With a strong academic foundation (CGPA 9.54) and deep curiosity for intelligent systems, "
        "I specialize in robotics software development, ROS2 middleware, and machine learning. "
        "I love building systems where software meets hardware — from gesture-controlled robotic arms "
        "to autonomous navigation stacks."
    ),
    "education": [
        {
            "degree": "B.E. in Robotics and Artificial Intelligence",
            "institution": "Dayananda Sagar College of Engineering, Bangalore",
            "period": "2023 – 2027 (Expected)",
            "score": "CGPA: 9.54 / 10",
            "icon": "🎓",
        },
        {
            "degree": "Intermediate (Class 11 & 12) — MPC",
            "institution": "Sri Chaitanya College",
            "period": "2021 – 2023",
            "score": "Percentage: 97.2%",
            "icon": "📚",
        },
        {
            "degree": "Secondary School (Class 10) — SSC",
            "institution": "Dr. KKR Gowtham School",
            "period": "2020 – 2021",
            "score": "Percentage: 94.17%",
            "icon": "🏫",
        },
    ],
    "skills": [
        {"name": "ROS2", "level": 85, "cat": "robotics"},
        {"name": "Python", "level": 92, "cat": "programming"},
        {"name": "Machine Learning", "level": 78, "cat": "ai"},
        {"name": "Computer Vision", "level": 75, "cat": "ai"},
        {"name": "C / C++", "level": 70, "cat": "programming"},
        {"name": "Gazebo Simulation", "level": 80, "cat": "robotics"},
        {"name": "Deep Learning", "level": 72, "cat": "ai"},
        {"name": "Linux / Ubuntu", "level": 88, "cat": "tools"},
        {"name": "URDF / Xacro", "level": 76, "cat": "robotics"},
        {"name": "Git", "level": 82, "cat": "tools"},
        {"name": "MediaPipe", "level": 74, "cat": "ai"},
        {"name": "Embedded Systems", "level": 65, "cat": "robotics"},
    ],
    "interests": [
        {"title": "Robotics Software", "icon": "🤖",
         "desc": "Building intelligent robotic systems with clean, modular software architectures."},
        {"title": "ROS2 Development", "icon": "⚙️",
         "desc": "Creating custom nodes, services, actions, and launch files for complex robotic applications."},
        {"title": "Machine Learning", "icon": "🧠",
         "desc": "Applying ML to robotics perception, decision-making, and reinforcement learning."},
        {"title": "Computer Vision", "icon": "👁️",
         "desc": "Object detection, gesture recognition, and giving robots the ability to see."},
    ],
    "projects": [
        {"title": "Gesture-Controlled Robotic Arm", "icon": "🦾",
         "desc": "5-DOF manipulator controlled via hand gestures using MediaPipe and ROS2 in Gazebo.",
         "tags": ["ROS2", "MediaPipe", "Gazebo", "Python"]},
        {"title": "Autonomous Navigation Stack", "icon": "🗺️",
         "desc": "Nav2 stack for differential drive robot with SLAM and obstacle avoidance.",
         "tags": ["ROS2", "Nav2", "SLAM", "Gazebo"]},
        {"title": "ML Object Classifier", "icon": "📦",
         "desc": "CNN model for real-time object classification integrated with ROS2 pick-and-place.",
         "tags": ["PyTorch", "CNN", "ROS2", "OpenCV"]},
    ],
}


@app.route("/")
def home():
    return render_template("index.html", data=PORTFOLIO)


@app.route("/api/contact", methods=["POST"])
def contact():
    payload = request.get_json(silent=True) or {}
    name = payload.get("name", "").strip()
    email = payload.get("email", "").strip()
    message = payload.get("message", "").strip()
    if not all([name, email, message]):
        return jsonify({"status": "error", "msg": "All fields are required."}), 400
    print(f"\n📬 New message from {name} <{email}>: {message}\n")
    return jsonify({"status": "success", "msg": "Message received! I'll get back to you soon."})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
