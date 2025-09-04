import streamlit as st
import subprocess
import paramiko
import streamlit.components.v1 as components
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import smtplib, ssl
import boto3
import google.generativeai as genai
import cv2
import requests
import tempfile
import psutil
from PIL import Image
import pywhatkit
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer
from botocore.exceptions import NoCredentialsError
from googlesearch import search
import speech_recognition as sr
import pyttsx3
from duckduckgo_search import DDGS


st.set_page_config(page_title="Automation Dashboard", layout="wide")

st.markdown(
    """
    <h1 style='text-align: center; 
               font-size: 2.8em;
               color: #0A84FF;
               margin-bottom: 0;'>
        ⚡ Automation Dashboard
    </h1>
    <hr style="border: 1px solid #ddd; margin: 10px 0 25px 0;">
    """,
    unsafe_allow_html=True
)


tabs = st.tabs([
    "🏠 Home", 
    "🐍 Python Automation", 
    "💻 Linux Command Center", 
    "🐳 Docker | 📜 JS | 🤖 ML",
    "🌿 Git", 
    "☸️ Kubernetes", 
    "📊 Machine Learning", 
    "🌐 Full Stack Web Dev", 
    "☁️ AWS", 
    "🚀 Final Projects"
])



# --------------- Home -----------------
with tabs[0]:
    st.markdown("<h2 style='text-align: center; color: #4CAF50;'>⚡ Welcome to the Automation Dashboard</h2>", unsafe_allow_html=True)

    st.markdown(
        """
        <p style="text-align: center; font-size: 18px; color: #cccccc;">
        A unified platform combining <b>real-time automation tools</b>, 
        <b>command centers</b>, and <b>project demos</b>.  
        Navigate through the sections above to explore various domains of DevOps, ML, and Automation.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div style="font-size: 16px; line-height: 1.8; padding-left: 20px;"> <center>
        ✅ <b>Python & Linux Tools</b> - Scripts and command execution in real-time<br>  
        🐳 <b>Dockerized Apps</b> - Run and manage containerized applications  <br>
        🌐 <b>Web Development</b> - Frontend snippets and full-stack integrations  <br>
        ☁️ <b>Cloud Automation</b> - AWS, Kubernetes & CI/CD workflows  <br>
        🤖 <b>Machine Learning</b> - Interactive ML & AI model demos  </center>
        </div>
        """,
        unsafe_allow_html=True
    )

# ----------------- Python Automation ------------------
with tabs[1]:
    st.markdown("<h2 style='text-align: center; color:#00ADB5;'> Python Automation</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-size:16px; color:#cccccc;'>Choose from powerful automation utilities below</p>", unsafe_allow_html=True)

    st.markdown("---")

    task = st.selectbox(
        " Select a task to perform:",
        [
            "Read System RAM",
            "Send WhatsApp Message",
            "Send Email (Gmail SMTP)",
            "Search Google and Show Links",
            "Generate Digital Image",
            "Swap Faces in Two Images",
        ]
    )

    st.markdown("###  Selected Task: " + task)

    # ----------------------- TASK HANDLING ------------------------ 
    if task == "Read System RAM":
        with st.container():
            st.info("Fetching system memory details...")
            ram = psutil.virtual_memory()
            col1, col2, col3 = st.columns(3)
            col1.metric(" Total RAM (GB)", f"{ram.total / (1024 ** 3):.2f}")
            col2.metric(" Available RAM (GB)", f"{ram.available / (1024 ** 3):.2f}")
            col3.metric(" RAM Usage (%)", f"{ram.percent}%")

    elif task == "Send WhatsApp Message":
        st.warning(" This opens WhatsApp Web at the scheduled time.")
        phone = st.text_input(" Recipient number (e.g. +919876543210)")
        message = st.text_area(" Enter your message")
        col1, col2 = st.columns(2)
        hour = col1.number_input(" Hour (24h format)", 0, 23, 15)
        minute = col2.number_input("⏱ Minute", 0, 59, 30)
        if st.button(" Send via WhatsApp"):
            try:
                pywhatkit.sendwhatmsg(phone, message, hour, minute, wait_time=10)
                st.success(" WhatsApp message scheduled successfully!")
            except Exception as e:
                st.error(f" Error: {e}")

    elif task == "Send Email (Gmail SMTP)":
        st.markdown(" <b>Send an Email via Gmail SMTP</b>", unsafe_allow_html=True)
        sender_email = st.text_input(" Sender Gmail (App Password Required)")
        sender_pass = st.text_input(" App Password", type="password")
        receiver_email = st.text_input(" Receiver Email")
        subject = st.text_input(" Subject")
        body = st.text_area(" Email Body")
        if st.button(" Send Email"):
            msg = f"Subject: {subject}\n\n{body}"
            try:
                context = ssl.create_default_context()
                with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                    server.login(sender_email, sender_pass)
                    server.sendmail(sender_email, receiver_email, msg)
                st.success(" Email sent successfully!")
            except Exception as e:
                st.error(f" Failed to send email: {e}")

    elif task == "Search Google and Show Links":
        query = st.text_input(" Search Google for:")
        if st.button(" Show Results"):
            try:
                results = list(search(query, num_results=5))
                st.markdown("###  Top 5 Results:")
                for r in results:
                    st.markdown(f"-  [{r}]({r})")
            except Exception as e:
                st.error(f" Google search failed: {e}")

    elif task == "Generate Digital Image":
        st.markdown(" Click below to generate a random digital image")
        if st.button(" Generate Image"):
            arr = np.random.randint(0, 256, (256, 256, 3), dtype=np.uint8)
            img = Image.fromarray(arr)
            st.image(img, caption=" Random Digital Image", use_column_width=True)

    elif task == "Swap Faces in Two Images":
        st.markdown(" Upload 2 face images (front-facing, clear)")
        img1 = st.file_uploader(" Upload Image 1", type=["jpg", "png"])
        img2 = st.file_uploader(" Upload Image 2", type=["jpg", "png"])
        if st.button(" Swap Faces"):
            if img1 and img2:
                file1 = tempfile.NamedTemporaryFile(delete=False).name + ".jpg"
                file2 = tempfile.NamedTemporaryFile(delete=False).name + ".jpg"
                with open(file1, "wb") as f: f.write(img1.read())
                with open(file2, "wb") as f: f.write(img2.read())

                face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
                imgA = cv2.imread(file1); imgB = cv2.imread(file2)
                grayA, grayB = cv2.cvtColor(imgA, cv2.COLOR_BGR2GRAY), cv2.cvtColor(imgB, cv2.COLOR_BGR2GRAY)
                facesA, facesB = face_cascade.detectMultiScale(grayA), face_cascade.detectMultiScale(grayB)

                if len(facesA) and len(facesB):
                    (x1, y1, w1, h1) = facesA[0]
                    (x2, y2, w2, h2) = facesB[0]
                    faceA = cv2.resize(imgA[y1:y1+h1, x1:x1+w1], (w2, h2))
                    faceB = cv2.resize(imgB[y2:y2+h2, x2:x2+w2], (w1, h1))
                    imgA[y1:y1+h1, x1:x1+w1] = faceB
                    imgB[y2:y2+h2, x2:x2+w2] = faceA

                    col1, col2 = st.columns(2)
                    col1.image(imgA, channels="BGR", caption="Image 1 (Face Swapped)")
                    col2.image(imgB, channels="BGR", caption="Image 2 (Face Swapped)")
                else:
                    st.error(" Could not detect faces in one or both images.")
            else:
                st.warning(" Please upload both images first.")




# ---======================Linux Command Center (WSL)============================= ---
with tabs[2]:
    st.markdown("<h2 style='text-align: center; color:#FF9800;'>🐧 Linux Command Center</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-size:16px; color:#cccccc;'>Run Linux commands via <b>WSL 9.5</b> or <b>Remote SSH</b></p>", unsafe_allow_html=True)
    st.markdown("---")

    run_mode = st.radio(" Select Mode:", ["Local WSL", "Remote SSH"], horizontal=True)

    # -----==================== WSL MODE==================-------- 
    if run_mode == "Local WSL":
        st.markdown("###  WSL Linux ")

        linux_cmd = st.text_input(" Enter your Linux command:", key="linux_input")
        col1, col2 = st.columns([1, 3])
        use_sudo = col1.checkbox(" Use sudo")
        run_btn = col2.button(" Run Command", key="linux_run_button")

        if "cmd_history" not in st.session_state:
            st.session_state.cmd_history = []

        if run_btn:
            if linux_cmd.strip():
                full_cmd = f"sudo {linux_cmd}" if use_sudo else linux_cmd
                st.session_state.cmd_history.append(full_cmd)
                try:
                    output = subprocess.check_output(
                        ["wsl.exe", full_cmd],
                        stderr=subprocess.STDOUT,
                        text=True,
                        shell=True
                    )
                    st.success(" Command executed successfully!")
                    st.markdown("** Command Output:**")
                    st.code(output, language="bash")
                except subprocess.CalledProcessError as e:
                    st.error(" Command Failed:")
                    st.code(e.output, language="bash")
            else:
                st.warning(" Please enter a command to run.")

        st.markdown("---")
        st.markdown("####  Command History")
        if st.session_state.cmd_history:
            for cmd in reversed(st.session_state.cmd_history[-5:]):
                st.markdown(f"🔹 `{cmd}`")
        else:
            st.info(" No commands run yet.")

    # ==================---------- SSH --------===================
    elif run_mode == "Remote SSH":
        st.markdown("###  SSH Configuration")

        ssh_ip = st.text_input(" Server IP Address")
        ssh_user = st.text_input(" Username", key="ssh_user_linux")
        ssh_pass = st.text_input(" Password", type="password", key="ssh_pass_linux")

        ssh_cmd = st.text_input(" Enter command to run remotely:")
        run_ssh = st.button(" Run SSH Command", key="ssh_run_btn")

        if run_ssh:
            if ssh_ip and ssh_user and ssh_pass and ssh_cmd.strip():
                try:
                    client = paramiko.SSHClient()
                    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    client.connect(ssh_ip, username=ssh_user, password=ssh_pass)

                    stdin, stdout, stderr = client.exec_command(ssh_cmd)
                    output = stdout.read().decode()
                    error = stderr.read().decode()

                    if output:
                        st.success(" Command executed successfully!")
                        st.code(output, language="bash")
                    if error:
                        st.error(" Error Output:")
                        st.code(error, language="bash")

                    client.close()
                except Exception as e:
                    st.error(f" SSH connection failed: {e}")
            else:
                st.warning(" Please provide all SSH credentials and a command to run.")


# ================== Docker + JS + ML ==========================
with tabs[3]:
    st.markdown("<h2 style='text-align:center; color:#2196F3;'> Docker + JavaScript +  Machine Learning</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-size:16px; color:#cccccc;'>Explore containerized apps, browser demos, and ML models in one place.</p>", unsafe_allow_html=True)
    st.markdown("---")


    sub_tabs = st.tabs([" Docker Tasks","", " JavaScript Tasks","", " Machine Learning"])

    # ======================= DOCKER =========================
    with sub_tabs[0]:
        st.markdown("###  Docker Remote Execution (via SSH)")

        ssh_ip = st.text_input(" RHEL Server IP", key="ssh_ip_docker")
        ssh_user = st.text_input(" Username", key="ssh_user_docker")
        ssh_pass = st.text_input(" Password", type="password", key="ssh_pass_docker")
        docker_ssh_cmd = st.text_input(" Enter Docker command to run:", key="docker_cmd_docker")
        run_ssh_docker = st.button(" Execute Docker Command", key="docker_ssh_run")

        if run_ssh_docker:
            if ssh_ip and ssh_user and ssh_pass and docker_ssh_cmd.strip():
                try:
                    import paramiko
                    client = paramiko.SSHClient()
                    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    client.connect(ssh_ip, username=ssh_user, password=ssh_pass)

                    stdin, stdout, stderr = client.exec_command(docker_ssh_cmd)
                    output, error = stdout.read().decode(), stderr.read().decode()

                    if output:
                        st.success(" Command executed successfully!")
                        st.code(output, language="bash")
                    if error:
                        st.error(" Error Output:")
                        st.code(error, language="bash")

                    client.close()
                except Exception as e:
                    st.error(f" SSH Connection Failed: {e}")
            else:
                st.warning(" Please provide all SSH credentials and a Docker command.")

    # ====================== JAVASCRIPT ========================
    with sub_tabs[1]:
        st.markdown("###  JavaScript Demos (Browser Based)")

        js_task = st.selectbox(" Select a JavaScript Demo:", [
            " Capture Photo from Webcam",
            " Mic to Text (Web Speech API)",
            " Video Recording UI",
            " Drag & Drop Box",
            " Send WhatsApp Message",
            " Prompt to Image (Demo)"
        ])

        if js_task == " Capture Photo from Webcam":
            st.info("Use your webcam to capture a picture")
            components.html(""" 
                <video id="video" width="300" autoplay></video>
                <button onclick="takePhoto()"> Capture</button>
                <canvas id="canvas" width="300" height="200" style="display:none;"></canvas>
                <script>
                    navigator.mediaDevices.getUserMedia({ video: true })
                      .then(stream => { document.getElementById('video').srcObject = stream; });
                    function takePhoto() {
                      const canvas = document.getElementById('canvas');
                      const context = canvas.getContext('2d');
                      context.drawImage(document.getElementById('video'), 0, 0, 300, 200);
                      alert(" Photo captured! (Not saved in Streamlit demo)");
                    }
                </script>
            """, height=300)

        elif js_task == " Mic to Text (Web Speech API)":
            st.info("Convert speech to text using browser's Web Speech API")
            components.html(""" 
                <button onclick="startDictation()">🎤 Start Listening</button>
                <p id="output"></p>
                <script>
                function startDictation() {
                  var recognition = new webkitSpeechRecognition();
                  recognition.continuous = false;
                  recognition.lang = "en-US";
                  recognition.start();
                  recognition.onresult = function(e) {
                    document.getElementById("output").innerText = e.results[0][0].transcript;
                    recognition.stop();
                  }
                }
                </script>
            """, height=200)

        elif js_task == " Video Recording UI":
            st.info("Record video directly in your browser (demo only, file not saved).")
            components.html(""" 
                <video id="preview" width="300" autoplay muted></video>
                <button onclick="startRecord()"> Start</button>
                <button onclick="stopRecord()"> Stop</button>
                <script>
                  let recorder, stream;
                  async function startRecord() {
                    stream = await navigator.mediaDevices.getUserMedia({ video: true });
                    document.getElementById('preview').srcObject = stream;
                    recorder = new MediaRecorder(stream);
                    recorder.start();
                  }
                  function stopRecord() {
                    recorder.stop(); stream.getTracks().forEach(track => track.stop());
                    alert(" Recording stopped. File not saved.");
                  }
                </script>
            """, height=300)

        elif js_task == " Drag & Drop Box":
            st.info("Drag and move the blue box on screen.")
            components.html(""" 
                <style>
                  #box { width:100px; height:100px; background:lightblue; position:absolute; cursor:move; }
                </style>
                <div id="box" draggable="true"> Drag Me</div>
                <script>
                  let box = document.getElementById('box');
                  box.onmousedown = function(event) {
                    let shiftX = event.clientX - box.getBoundingClientRect().left;
                    let shiftY = event.clientY - box.getBoundingClientRect().top;
                    function moveAt(pageX, pageY) {
                      box.style.left = pageX - shiftX + 'px';
                      box.style.top = pageY - shiftY + 'px';
                    }
                    function onMouseMove(event) { moveAt(event.pageX, event.pageY); }
                    document.addEventListener('mousemove', onMouseMove);
                    box.onmouseup = function() { document.removeEventListener('mousemove', onMouseMove); box.onmouseup = null; };
                  };
                </script>
            """, height=200)

        elif js_task == " Send WhatsApp Message":
            number = st.text_input(" Enter number (+91...)", "+91")
            message = st.text_area(" Enter your message")
            if st.button("Open WhatsApp"):
                if number and message:
                    msg_url = f"https://wa.me/{number}?text={message.replace(' ', '%20')}"
                    st.markdown(f"[Click here to send message on WhatsApp]({msg_url})")
                else:
                    st.warning(" Please enter number and message.")

        elif js_task == " Prompt to Image (Demo)":
            prompt = st.text_input(" Enter a prompt:")
            if st.button("Simulate Image Generation"):
                st.info(f"Would generate an image for: **{prompt}**")

    # ===================== MACHINE LEARNING =======================
    with sub_tabs[2]:
        st.subheader(" Machine Learning - Salary Prediction")

    st.markdown("""
    This demo shows a simple **Linear Regression Model** to predict salaries based on years of experience.  
    Upload your dataset or use the sample dataset provided.
    """)


    data = {
        "YearsExperience": [1.1, 2, 3.2, 4.5, 5.3, 6.8, 8.2, 9.5, 10.3],
        "Salary": [39343, 46205, 64445, 73278, 83088, 93940, 112635, 121872, 132870]
    }
    df = pd.DataFrame(data)

    
    uploaded_file = st.file_uploader(" Upload CSV file (YearsExperience, Salary)", type=["csv"])
    if uploaded_file:
        df = pd.read_csv(uploaded_file)

    st.write("### Dataset Preview")
    st.dataframe(df)

    
    X = df[["YearsExperience"]]
    y = df["Salary"]
    model = LinearRegression()
    model.fit(X, y)

    
    years_exp = st.slider("Select Years of Experience", 0.0, 20.0, 3.0, 0.5)
    predicted_salary = model.predict([[years_exp]])[0]

    st.success(f" Predicted Salary for {years_exp} years of experience: **${predicted_salary:,.2f}**")

    
    fig, ax = plt.subplots()
    ax.scatter(X, y, color="blue", label="Actual Data")
    ax.plot(X, model.predict(X), color="red", label="Regression Line")
    ax.scatter(years_exp, predicted_salary, color="green", s=100, label="Your Prediction")
    ax.set_xlabel("Years of Experience")
    ax.set_ylabel("Salary")
    ax.legend()
    st.pyplot(fig)

# =================Git===================
with tabs[4]:
    st.markdown("<h2 style='text-align: center; color:#b19ff9;'>Git</h2>", unsafe_allow_html=True)
    st.subheader(" Git Toolkit")

    st.markdown("""
    Manage your Git workflow directly from this dashboard.  
    Select a Git operation, provide the required inputs, and execute it inside your **WSL project directory**.
    """)

    git_task = st.selectbox(" Choose a Git operation:", [
        "Initialize New Git Repo",
        "Add File and Commit",
        "Create New Branch",
        "Merge Branch into Main",
        "View Git Log",
        "Fork + Clone + PR (Instructions)"
    ])

    project_path = st.text_input(" Enter your WSL project directory path:")

    def run_git(cmd):
        """Helper to run git commands in WSL"""
        try:
            result = subprocess.check_output(
                ["wsl", cmd],
                stderr=subprocess.STDOUT,
                shell=True,
                text=True
            )
            st.success(" Command executed successfully")
            st.code(result, language="bash")
        except subprocess.CalledProcessError as e:
            st.error(" Error executing command:")
            st.code(e.output, language="bash")

    # Git Tasks
    if git_task == "Initialize New Git Repo":
        if st.button(" Initialize Git Repo"):
            if project_path.strip():
                run_git(f"cd {project_path} && git init")
            else:
                st.warning(" Please enter a valid project path.")

    elif git_task == "Add File and Commit":
        filename = st.text_input(" Enter filename to create (e.g., README.md):")
        commit_msg = st.text_input(" Enter commit message:")
        if st.button(" Add & Commit File"):
            if project_path.strip() and filename.strip() and commit_msg.strip():
                run_git(f'cd {project_path} && touch {filename} && git add {filename} && git commit -m "{commit_msg}"')
            else:
                st.warning(" Please provide filename and commit message.")

    elif git_task == "Create New Branch":
        branch = st.text_input(" New branch name:")
        if st.button(" Create Branch"):
            if project_path.strip() and branch.strip():
                run_git(f"cd {project_path} && git checkout -b {branch}")
            else:
                st.warning(" Please enter a branch name.")

    elif git_task == "Merge Branch into Main":
        merge_branch = st.text_input("Branch to merge into main:")
        if st.button(" Merge Now"):
            if project_path.strip() and merge_branch.strip():
                run_git(f"cd {project_path} && git checkout main && git merge {merge_branch}")
            else:
                st.warning(" Please enter a branch name to merge.")

    elif git_task == "View Git Log":
        if st.button(" Show Git Log"):
            if project_path.strip():
                run_git(f"cd {project_path} && git log --oneline --graph --decorate")
            else:
                st.warning(" Please enter a valid project path.")

    elif git_task == "Fork + Clone + PR (Instructions)":
        st.markdown("""
        ###  GitHub Fork + Pull Request Workflow

        1. **Fork a repository** via GitHub  
        2. Clone it locally:  
        ```bash
        git clone https://github.com/agrimmm24/myport
        ```
        3. Create a new branch for your changes:  
        ```bash
        git checkout -b feature-branch
        ```
        4. Make your changes, then commit & push:  
        ```bash
        git add .
        git commit -m "Your changes"
        git push origin feature-branch
        ```
        5. Open a **Pull Request** from GitHub’s web interface 🎉
        """)



# =================== Kubernetes ========================
with tabs[5]:
    st.markdown("<h2 style='text-align: center; color:#ffff00;'>Kubernetes</h2>", unsafe_allow_html=True)
    st.subheader(" Kubernetes Command Center (WSL Based)")
    st.markdown("Run your Kubernetes commands securely on a remote RHEL server.")

    with st.expander(" SSH Credentials", expanded=True):
        ssh_ip = st.text_input(" RHEL IP Address", key="k8s_ip")
        ssh_user = st.text_input(" Username", key="ssh_user_k8s")
        ssh_pass = st.text_input(" Password", type="password", key="ssh_pass_k8s")

    k8s_cmd = st.text_input(
        " Enter Kubernetes command",
        value="kubectl get pods -A",
        key="k8s_cmd_input"
    )

    run_ssh_k8s = st.button(" Execute K8s Command", key="k8s_run")

    if run_ssh_k8s:
        if ssh_ip and ssh_user and ssh_pass and k8s_cmd.strip():
            try:
                import paramiko
                with st.spinner("Connecting to remote server..."):
                    client = paramiko.SSHClient()
                    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    client.connect(ssh_ip, username=ssh_user, password=ssh_pass)

                    stdin, stdout, stderr = client.exec_command(k8s_cmd)
                    output = stdout.read().decode()
                    error = stderr.read().decode()
                    client.close()

                if output:
                    st.success(" Command executed successfully!")
                    st.markdown("###  Remote Kubernetes Output:")
                    st.code(output, language="bash")
                if error:
                    st.error(" Error Output:")
                    st.code(error, language="bash")

            except Exception as e:
                st.error(f" SSH Connection Failed: {e}")
        else:
            st.warning(" Please fill in all fields to run the Kubernetes command.")


# =================== Machine Learning ========================
with tabs[6]:
    st.markdown("<h2 style='text-align: center; color:#738fa7;'>Machine Learning</h2>", unsafe_allow_html=True)
    st.subheader(" ML Research ")
    st.markdown("### Machine Learning Tools")

    ml_task = st.selectbox("Choose an ML task to perform:", [
        " Linear Regression",
        " Visualize Activation Functions",
        " Data Imputation",
        " LLM Structure ",
        " Weather Prediction Model"
    ])

    if ml_task == " Linear Regression ":
        st.markdown("Generate random data and run Linear Regression:")
        X = np.random.rand(100, 1) * 10
        y = 3.5 * X + np.random.randn(100, 1) * 2

        model = LinearRegression()
        model.fit(X, y)
        y_pred = model.predict(X)

        fig, ax = plt.subplots()
        ax.scatter(X, y, color='blue', label='Data')
        ax.plot(X, y_pred, color='red', label='Regression Line')
        ax.set_title("Linear Regression")
        ax.legend()
        st.pyplot(fig)

        st.write(f"**Model Coefficient (slope):** {model.coef_[0][0]:.2f}")
        st.write(f"**Intercept:** {model.intercept_[0]:.2f}")

    elif ml_task == " Visualize Activation Functions":
        x = np.linspace(-10, 10, 200)
        relu = np.maximum(0, x)
        sigmoid = 1 / (1 + np.exp(-x))
        tanh = np.tanh(x)

        fig, ax = plt.subplots()
        ax.plot(x, relu, label='ReLU')
        ax.plot(x, sigmoid, label='Sigmoid')
        ax.plot(x, tanh, label='Tanh')
        ax.set_title("Activation Functions")
        ax.legend()
        st.pyplot(fig)

    elif ml_task == " Data Imputation ":
        st.markdown("Impute missing values in a small dataset:")
        data = {'Feature1': [1, 2, np.nan, 4],
                'Feature2': [7, np.nan, 9, 10]}
        df = pd.DataFrame(data)
        st.write("Original Data:")
        st.dataframe(df)

        imputer = SimpleImputer(strategy="mean")
        imputed_df = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)
        st.write("After Imputation (Mean):")
        st.dataframe(imputed_df)

    elif ml_task == " LLM Structure ":
        st.markdown("""
        ###  LLM Architecture - Example Overview

        **Layers:**
        - Embedding Layer
        - Positional Encoding
        - Transformer Blocks (Multi-Head Attention + Feed Forward)
        - Normalization & Dropout
        - Final Linear + Softmax

        **Neurons & Activation:**
        - Dense layers with GELU/RELU activations
        - Attention mechanism to weigh tokens
        - Stack of identical transformer layers (e.g., GPT-3 has 96)

        **Typical Output:**
        - Probabilities over vocabulary for next token
        - Generated one token at a time

        **Want to build a mini-LLM?** Use: `transformers`, `torch`, `sentencepiece`, `peft`
        """)

    elif ml_task == " Weather Prediction Model":
        st.markdown("###  Weather Prediction with Linear Regression")
        city = st.text_input("Enter city name:", "New Delhi")
        days = st.slider("Select number of past days for training:", 10, 100, 30)

        if st.button("Train Weather Model"):
           
            X = np.arange(1, days+1).reshape(-1, 1)
            y = 25 + 0.1 * X + np.random.randn(days, 1)  

            
            model = LinearRegression()
            model.fit(X, y)

            
            future_days = np.arange(days+1, days+8).reshape(-1, 1)
            future_pred = model.predict(future_days)

          
            fig, ax = plt.subplots()
            ax.plot(X, y, "bo-", label="Past Temperatures")
            ax.plot(future_days, future_pred, "ro--", label="Predicted Temperatures")
            ax.set_title(f"Weather Forecast for {city}")
            ax.set_xlabel("Days")
            ax.set_ylabel("Temperature (°C)")
            ax.legend()
            st.pyplot(fig)

            st.success(f" Weather model trained for {city}.")
            st.write(f"**Trend Coefficient:** {model.coef_[0][0]:.2f}")
            st.write(f"**Intercept (Base Temp):** {model.intercept_[0]:.2f}")



#===========================Full Stack==================================
import streamlit as st
import streamlit.components.v1 as components
import cv2
import os
from datetime import datetime

# ------------------- Full Stack Section -------------------
with tabs[7]:
    st.markdown("<h2 style='text-align: center; color:#B4F8C8;'>Full Stack</h2>", unsafe_allow_html=True)
    st.subheader(" Web Development Snippets")
    st.markdown("### Full Stack Web Development ")

    fullstack_task = st.selectbox("Choose a full stack feature to demo:", [
        " Capture Image",
        " Record Video ",
        " Search Google & Display Links",
        " ChatGPT Text Prompt & Response",
        " Voice Prompt to ChatGPT ",
        " ChatGPT Prompt to Image "
    ])

    # Capture Image 
    if fullstack_task == " Capture Image & Save":
        st.markdown("### Click picture")

        img_file = st.camera_input("Capture an image")

        if img_file:
            save_path = f"captured_image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            with open(save_path, "wb") as f:
                f.write(img_file.getbuffer())

            st.success(f" Image saved at: {os.path.abspath(save_path)}")
            st.image(save_path, caption="Captured Image")

    # Record Video
    elif fullstack_task == " Record Video ":
        st.markdown("### Record a Video (using your webcam)")

        if st.button("Start Recording"):
            cap = cv2.VideoCapture(0)
            fourcc = cv2.VideoWriter_fourcc(*"XVID")
            save_path = f"captured_video_{datetime.now().strftime('%Y%m%d_%H%M%S')}.avi"
            out = cv2.VideoWriter(save_path, fourcc, 20.0, (640, 480))

            st.info(" Recording... press 'Stop Recording' when done")

            frame_window = st.empty()

            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                out.write(frame)
                frame_window.image(frame, channels="BGR")

                if st.button("Stop Recording"):
                    break

            cap.release()
            out.release()
            cv2.destroyAllWindows()

            st.success(f" Video saved at: {os.path.abspath(save_path)}")
            st.video(save_path)

    # Search Google
    elif fullstack_task == " Search Google & Display Links":
        keyword = st.text_input("Enter a name or keyword to search:")

        if st.button("Search"):
            if keyword:
                from duckduckgo_search import DDGS
                with DDGS() as ddgs:
                    results = ddgs.text(keyword, max_results=5)
                st.markdown("### Top Search Links:")
                for r in results:
                    st.markdown(f"- [{r['title']}]({r['href']})")
            else:
                st.warning(" Please enter a keyword.")

    # ChatGPT Text
    elif fullstack_task == " ChatGPT Text Prompt & Response":
      st.markdown("### Gemini Text Response ")

    gpt_prompt = st.text_area("Enter your prompt:")

    if st.button("Generate Response"):
        if gpt_prompt:
            import google.generativeai as genai


            
            client = genai.configure(api_key="AIzaSyBcaSAM_AsYpUqsdjpZdZt6w61v2ZPS0Ag")

            model = genai.GenerativeModel("gemini-2.5-flash")
            response = model.generate_content(gpt_prompt)

            st.success("### Gemini Response:")
            st.write(response.text)
        else:
            st.warning("Please enter a prompt.")


    # Voice Prompt
    elif fullstack_task == " Voice Prompt to ChatGPT":
        st.markdown("### 🎙️ Voice Prompt to Gemini ")

    components.html("""
    <button onclick="startDictation()">🎤 Speak Now</button>
    <p id="speechOut"></p>

    <script>
    function startDictation() {
      var rec = new webkitSpeechRecognition();
      rec.continuous = false;
      rec.lang = "en-US";
      rec.start();
      rec.onresult = function(e) {
        var transcript = e.results[0][0].transcript;
        document.getElementById("speechOut").innerText = transcript;
        // send recognized text to Streamlit via query param
        const streamlitEvent = {type: "streamlit:setQueryParams", speech: transcript};
        window.parent.postMessage(streamlitEvent, "*");
        rec.stop();
      }
    }
    </script>
    """, height=150)

    
    speech_text = st.experimental_get_query_params().get("speech", [""])[0]

    if speech_text:
        st.info(f"🗣️ You said: {speech_text}")

        
        from google import genai
        client = genai.Client(api_key="AIzaSyBcaSAM_AsYpUqsdjpZdZt6w61v2ZPS0Ag")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=speech_text
        )

        st.success("### Gemini Response:")
        st.write(response.text)

    # ChatGPT to Image 
    elif fullstack_task == " ChatGPT Prompt to Image":
       st.markdown("### Prompt → Image Generator ")

    prompt = st.text_input("Describe the image you want to generate:")

    if st.button("Generate Image"):
        if prompt.strip():
            try:
                import google.generativeai as genai
                import PIL.Image
                import base64
                import io

                
                genai.configure(api_key="AIzaSyBcaSAM_AsYpUqsdjpZdZt6w61v2ZPS0Ag")

            
                model = genai.GenerativeModel("gemini-2.5-flash")
                response = model.generate_images(prompt=prompt)

                if response.generated_images:
                    
                    img_data = response.generated_images[0]
                    image_bytes = base64.b64decode(img_data)
                    image = PIL.Image.open(io.BytesIO(image_bytes))

                    st.image(image, caption=f"Generated Image for: {prompt}", use_column_width=True)
                else:
                    st.warning("⚠️ No image generated, try another prompt.")

            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("⚠️ Please enter a prompt.")



# ======================= AWS Automation======================
import streamlit as st
import boto3
from botocore.exceptions import NoCredentialsError
import requests

with tabs[8]:
    st.markdown("<h2 style='text-align: center; color:#e7d2cc;'>AWS Automation</h2>", unsafe_allow_html=True)
    st.subheader(" AWS Cloud Automation (via Boto3)")
    st.markdown("""
    ###  Unified AWS Automation Dashboard  

    This section provides **hands-on automation utilities** for the most commonly used AWS services.  
    Each tool leverages the official **Boto3 SDK** and demonstrates real-world DevOps workflows.  

    **Features Available:**  
    -  EC2 Instance Management (Launch/Terminate)  
    -  CloudWatch Log Insights  
    -  S3 File Upload (Presigned URLs)  
    -  Speech-to-Text with AWS Transcribe  
    -  Lambda to MongoDB Integration (Simulated)  

    ---
    """)

    aws_task = st.selectbox(" Select AWS operation to perform:", [
        " Launch EC2 Instance",
        " Terminate EC2 Instance",
        " Read CloudWatch Logs",
        " Upload File to S3 (Presigned URL)",
        " Convert Audio to Text using Transcribe",
        " Lambda to MongoDB (Simulated)"
    ])

   
    if aws_task == " Launch EC2 Instance":
        st.markdown("###  Launch a New EC2 Instance")
        with st.expander(" About this action"):
            st.info("This will spin up a new EC2 instance using the provided AMI and key pair.")

        region = st.text_input(" Region", "us-east-1")
        ami = st.text_input(" AMI ID", "ami-0c02fb55956c7d316") 
        instance_type = st.text_input(" Instance Type", "t2.micro")
        key = st.text_input(" Key Pair Name")

        if st.button("Launch EC2 Instance"):
            try:
                ec2 = boto3.resource("ec2", region_name=region)
                instance = ec2.create_instances(
                    ImageId=ami, InstanceType=instance_type,
                    KeyName=key, MaxCount=1, MinCount=1
                )[0]
                st.success(f" Instance launched successfully! ID: `{instance.id}`")
            except Exception as e:
                st.error(f" {str(e)}")

    
    elif aws_task == " Terminate EC2 Instance":
        st.markdown("### Terminate an EC2 Instance")
        instance_id = st.text_input("Enter EC2 Instance ID:")
        if st.button("Terminate Instance"):
            try:
                ec2 = boto3.resource("ec2")
                inst = ec2.Instance(instance_id)
                inst.terminate()
                st.success(f" Termination initiated for `{instance_id}`")
            except Exception as e:
                st.error(f" {str(e)}")

    
    elif aws_task == " Read CloudWatch Logs":
        st.markdown("###  Read CloudWatch Logs")
        
        group = st.text_input("Enter Log Group Name (e.g., `/aws/lambda/test`)")
        if st.button("Fetch Logs"):
            try:
                logs = boto3.client("logs")
                streams = logs.describe_log_streams(logGroupName=group, limit=1)
                log_stream = streams['logStreams'][0]['logStreamName']
                events = logs.get_log_events(logGroupName=group, logStreamName=log_stream)
                st.markdown("####  Recent Log Events:")
                for e in events['events']:
                    st.code(e['message'], language="bash")
            except Exception as e:
                st.error(f" {str(e)}")

    
    elif aws_task == "Upload File to S3 (Presigned URL)":
        st.markdown("###  Upload File to S3")
        s3 = boto3.client("s3")
        bucket = st.text_input(" S3 Bucket Name")
        object_name = st.text_input(" Object Key (e.g., myfile.txt)")
        file = st.file_uploader(" Choose file to upload")

        if st.button("Generate Presigned URL"):
            try:
                url = s3.generate_presigned_url(
                    "put_object",
                    Params={"Bucket": bucket, "Key": object_name},
                    ExpiresIn=3600
                )
                st.success(" Presigned URL Generated (valid 1hr):")
                st.code(url, language="bash")

                if file:
                    res = requests.put(url, data=file.getvalue())
                    if res.status_code == 200:
                        st.success(" File uploaded successfully to S3!")
                    else:
                        st.error(" Upload failed.")
            except NoCredentialsError:
                st.error(" AWS credentials not found.")
            except Exception as e:
                st.error(f" {str(e)}")

    

    elif aws_task == " Convert Audio to Text using Transcribe":
        st.markdown("###  AWS Transcribe - Audio → Text")
        st.markdown("Upload an audio file (stored in **S3**) and transcribe it to text.")
        job = st.text_input(" Transcription Job Name")
        audio_url = st.text_input(" Public S3 Audio File URL")
        lang = st.selectbox(" Language", ["en-US", "hi-IN", "fr-FR"])

        if st.button("Start Transcription Job"):
            try:
                transcribe = boto3.client("transcribe")
                transcribe.start_transcription_job(
                    TranscriptionJobName=job,
                    Media={"MediaFileUri": audio_url},
                    MediaFormat="mp3",
                    LanguageCode=lang
                )
                st.success(f" Transcription job `{job}` started successfully!")
                st.info(" Use CloudWatch or Boto3 to check job status.")
            except Exception as e:
                st.error(f" {str(e)}")

    
    elif aws_task == " Lambda to MongoDB (Simulated)":
        st.markdown("###  Simulated Lambda → MongoDB Trigger")
        with st.expander(" Example Workflow"):
            st.markdown("""
            1. Create a **Lambda function** with Python runtime.  
            2. Install and import `pymongo` inside the Lambda layer.  
            3. Use the following sample code:
            """)
            st.code("""
from pymongo import MongoClient

def lambda_handler(event, context):
    client = MongoClient("mongodb+srv://username:pwd@cluster0.mongodb.net/")
    db = client["mydb"]
    db["collection"].insert_one({"event": event})
""", language="python")
            st.markdown("""
            4. Trigger this Lambda via **S3/CloudWatch/EventBridge**.  
            5. Ensure **VPC/Firewall rules** allow access to MongoDB Atlas.  
            """)


# ===================== Final project ========================
with tabs[9]:
    st.markdown("<h2 style='text-align: center; color:#868b8e;'>Final Integrated Projects</h2>", unsafe_allow_html=True)
    st.subheader(" Final Integrated Projects")
    st.markdown("""
    ###  Final Integrated Projects  
    Explore advanced integrated tools combining **automation, AI, and command centers**.  
    """)

    final_tool = st.selectbox(" Select a project to explore:", [
        " CommandHub (Streamlit Terminal)",
        " ChatGPT Automation Agent (Gemini 2.5 Flash)"
    ])


    if final_tool == " CommandHub (Streamlit Terminal)":
         st.markdown("####  Execute Commands on your System, WSL, Docker, Kubernetes, or via SSH")

    cmd_type = st.radio("Select Environment:", [
        "System (cmd/powershell)", 
        "WSL (Linux)", 
        "Linux SSH (RHEL)", 
        "Docker (via SSH to RHEL)", 
        "Kubernetes (via SSH to RHEL)"
    ])

    
    ssh_ip, ssh_user, ssh_pass = None, None, None
    if cmd_type in ["Linux SSH (RHEL)", "Docker (via SSH to RHEL)", "Kubernetes (via SSH to RHEL)"]:
        st.markdown("###  SSH Configuration (for RHEL)")
        ssh_ip = st.text_input(" SSH IP Address")
        ssh_user = st.text_input(" Username")
        ssh_pass = st.text_input(" Password", type="password")

    command = st.text_input(" Enter command:")

    
    if st.button(" Speak Command"):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            st.info(" Listening... Please speak your command.")
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
                command = recognizer.recognize_google(audio)
                st.success(f" Recognized Command: `{command}`")
            except Exception as e:
                st.error(f" Could not process audio: {e}")

    run_it = st.button(" Run Command", key="cmdhub_run_button")

    if run_it and command.strip():
        try:
            output = ""
            
            if cmd_type in ["System (cmd/powershell)", "WSL (Linux)"]:
                shell_cmd = command if cmd_type == "System (cmd/powershell)" else f"wsl {command}"
                output = subprocess.check_output(shell_cmd, shell=True, text=True, stderr=subprocess.STDOUT)

          
            elif cmd_type in ["Linux SSH (RHEL)", "Docker (via SSH to RHEL)", "Kubernetes (via SSH to RHEL)"]:
                if not (ssh_ip and ssh_user and ssh_pass):
                    st.warning(" Please enter SSH credentials.")
                else:
                    ssh = paramiko.SSHClient()
                    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    ssh.connect(ssh_ip, username=ssh_user, password=ssh_pass)

                   
                    if cmd_type == "Docker (via SSH to RHEL)":
                        exec_cmd = f"docker {command}"
                    elif cmd_type == "Kubernetes (via SSH to RHEL)":
                        exec_cmd = f"kubectl {command}"
                    else:
                        exec_cmd = command

                    stdin, stdout, stderr = ssh.exec_command(exec_cmd)
                    output = stdout.read().decode() + stderr.read().decode()
                    ssh.close()

            st.markdown(" **Command Output:**")
            st.code(output)

            
            if output.strip():
                engine = pyttsx3.init()
                engine.say(output[:1000])  
                engine.runAndWait()

        except subprocess.CalledProcessError as e:
            st.error(" Command Failed:")
            st.code(e.output)
    elif run_it:
        st.warning(" Enter a command first.")


        if final_tool == " ChatGPT Automation Agent (Gemini 2.5 Flash)":
          st.markdown("###  Gemini 2.5 Flash Assistant")
          st.caption("Ask anything via text or speech and get a smart AI response.")

    
    with st.expander("Provide Your Gemini API Key", expanded=True):
        api_key = st.text_input("Enter your Gemini API Key", type="password")

    if api_key:
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-2.5-flash")

            
            user_prompt = st.text_area(" Enter your prompt:")

            
            if st.button(" Speak Your Prompt"):
                recognizer = sr.Recognizer()
                with sr.Microphone() as source:
                    st.info(" Listening... Please speak clearly.")
                    try:
                        audio = recognizer.listen(source, timeout=8, phrase_time_limit=20)
                        user_prompt = recognizer.recognize_google(audio)
                        st.success(f" Recognized Prompt: `{user_prompt}`")
                    except Exception as e:
                        st.error(f" Could not process audio: {e}")

           
            if st.button(" Generate Response"):
                if user_prompt.strip():
                    with st.spinner(" Gemini is thinking..."):
                        response = model.generate_content(user_prompt)
                        answer = response.text

                        st.success(" AI Response:")
                        st.markdown(f"<div style='padding:15px; border-radius:10px; background-color:#f4f6f9; font-size:16px; line-height:1.6;'>{answer}</div>",
                                     unsafe_allow_html=True)

                        
                        try:
                            engine = pyttsx3.init()
                            engine.setProperty('rate', 175)  
                            engine.setProperty('volume', 1.0)  

                           
                            engine.say(answer[:1000])
                            engine.runAndWait()
                            st.audio("Voice response played successfully.")
                        except Exception as e:
                            st.error(f" Text-to-Speech failed: {e}")
                else:
                    st.warning(" Please provide a prompt before generating a response.")

        except Exception as e:
            st.error(" Failed to connect to Gemini API.")
            st.code(str(e))
    else:
        st.warning(" API key is required to use the Gemini agent.")