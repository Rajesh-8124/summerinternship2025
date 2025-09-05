import streamlit as st
import base64
import paramiko
import pywhatkit
import os
from twilio.rest import Client
from dotenv import load_dotenv
import smtplib
from googlesearch import search
from instabot import Bot
import psutil
import numpy as np
import cv2
import boto3
import pandas as pd
import tempfile
from PIL import Image
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer
import subprocess
import streamlit.components.v1 as components
import requests
from botocore.exceptions import NoCredentialsError
import speech_recognition as sr
import pyttsx3
from duckduckgo_search import DDGS
import google.generativeai as genai
# from google import genai
from datetime import datetime
import PIL.Image
import io

st.set_page_config(
    page_title = "Projects",
    page_icon = "🛠️",
    layout="wide",
)

def rrc(cmd):
    if"ssh_client" not in st.session_state or st.session_state.ssh_client is None:
        return "Not connected to any SSH session."
    try:
        one, two, three = st.session_state.ssh_client.exec_command(cmd)
        output = two.read().decode().strip()
        error = three.read().decode().strip()

        if output:
          st.code(output)
        if error:
          st.error(error)
    except Exception as e:
        st.error(f"Error running command: {e}")
    

    
if "page" not in st.session_state:
    st.session_state.page = "Home"

st.sidebar.subheader("Select a Section", divider = "rainbow")

if st.sidebar.button("Home"):
    st.session_state.page = "Home"
if st.sidebar.button("Linux"):
    st.session_state.page = "Linux"
if st.sidebar.button("Docker"):
    st.session_state.page = "Docker"
if st.sidebar.button("Social Media"):
    st.session_state.page = "Social Media"
if st.sidebar.button("Machine Learning"):
    st.session_state.page = "Machine Learning"
if st.sidebar.button("GitHub"):
    st.session_state.page = "GitHub"
if st.sidebar.button("Python automation"):
    st.session_state.page = "Python automation"
if st.sidebar.button("FullStack Web"):
    st.session_state.page = "FullStack Web"
if st.sidebar.button("AWS Automation"):
    st.session_state.page = "AWS Automation"

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#         linux part
# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

if st.session_state.page == "Linux":
    st.header("Linux Dashboard")
    st.subheader("Select a command to run and get output",divider= "gray")

#     st.markdown("<h3 style = 'text-align: center; color: rgb(60, 140, 125);'>Select a command to run</h3>", unsafe_allow_html = True)

    command = st.selectbox("Select a Command",["ls","cal", "date", "cd", "pwd", "mkdir", "rmdir", "cp", "mv", "rm", "touch", "cat", "head", "tail", "nano", "vim", "uname", "df -h", "free -h", "top", "uptime", "ping -c 4 www.google.com", "cat /etc/passwd", "ls -l", "id", "whoami", "su", "passwd", "id", "hostname", "useradd", "sudo reboot", "nmcli con down", "nmcli con up", "exit", "history"])

    extra_args = ""
    if command in ["cp", "mv"]:
        source = st.text_input("Source path")
        destination = st.text_input("Destination path")
        if source and destination:
            extra_args = f"{source} {destination}"
    elif command in ["touch", "cat", "rm", "nano", "vim"]:
        file_name = st.text_input("Enter file name")
        if file_name:
            extra_args = file_name
    elif command in ["mkdir", "rmdir"]:
        dir_name = st.text_input("Enter the directory name")
        if dir_name:
            extra_args = dir_name
    elif command in ["head", "tail"]:
        fname = st.text_input("enter the file name to look top or buttom")
        if fname:
            extra_args = fname
    elif command == "cd":
        dir = st.text_input("Enter a directory to go")
        if dir:
            extra_args = dir
    elif command == "id":
        uname = st.text_input("Enter the user name")
        if uname:
            extra_args = uname
    elif command == "su":
        usr = st.text_input("Enter the user namto switch")
        if usr:
            extra_args = f"-{usr}"
    elif command == "passwd":
        ur = st.text_input("Enter username to suitch")
        if ur:
            extra_args = ur
    elif command in ["nmcli con up", "nmcli con down"]:
        netcard = st.text_input("Enter the network card name")
        if netcard:
            extra_args = netcard
    elif command == "useradd":
        newur = st.text_input("Enter new user name")
        if newur:
            extra_args = newur


    if st.button("Run Command"):
        finalcommand = f"{command} {extra_args}".strip()
        st.markdown(f"**Running Command:** `{finalcommand}`")
        st.code(rrc(finalcommand))

        
# ------------------------------------------
#            docker part
# ------------------------------------------


elif st.session_state.page == "Docker":
    st.header("Docker Controllar dashboard")
    st.write("Here is your Docker content control panel ")
    
    st.markdown("<h1 color: rgb(18, 127, 230);'> Menu list of all docker commands and functions<h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)

    with col1:

        a = st.button("List running containers")
        if a:
            st.code(rrc("docker ps"))

        b = st.button("List all the containers")
        if b:
            st.code(rrc("docker ps -a"))

        c = st.button("List images")
        if c:
            st.code(rrc("docker images"))

        d = st.button("List all the containers id")
        if d:
            st.code(rrc("docker ps -aq"))

        e = st.button("List all the containers name")
        if e:
            st.code(rrc("docker ps -a --format '{{.Names}}'"))

        f = st.button("pull a image")
        if f:
            dimg = st.text_input("Give the image name")
            if dimg:
                st.code(rrc(f"docker pull {dimg}"))

        g = st.button("Launch a new container without giving name")
        if g:
            uimg = st.text_input("Enter a image name to use")
            if uimg:
                st.code(rrc(f"docker run -itd {uimg}"))
    
        h = st.button("Launch a new container with giving a name")
        if h:
            name = st.text_input("Enter name here")
            uimg = st.text_input("Enter a image name to use")
            if name and uimg:
                st.code(rrc(f"docker run -itd --name {name} {uimg}"))

        i = st.button("Stop a running container")
        if i:
            cname = st.text_input("Enter the container name or id")
            if cname:
                st.code(rrc(f"docker stop {cname}"))

        j = st.button("Start an exesting container")
        if j:
            cname = st.text_input("Enter the container name or id")
            if cname:
                st.code(rrc(f"docker start {cname}"))

    with col2:

        k = st.button("Restat a container")
        if k:
            cname = st.text_input("Enter the container name or id")
            if cname:
                st.code(rrc(f"docker restart {cname}"))

        l = st.button("Go to the terminal of a running container")
        if l:
           cname = st.text_input("Enter the container name or id")
           if cname:
               st.code(rrc(f"docker exec -it {cname}"))

        m = st.button("Delete a container")
        if m:
            cname = st.text_input("Enter the container name or id")
            if cname:
                st.code(rrc(f"docker rm {cname}"))

        n = st.button("View container logs")
        if n:
            cname = st.text_input("Enter the container name or id")
            if cname:
                st.code(rrc(f"docker logs {cname}"))

        o = st.button("Remove a image")
        if o:
            cname = st.text_input("Enter the container name or id")
            if cname:
                st.code(rrc(f"docker rmi {cname}"))

        p = st.button("Build a image of a contaier")
        if p:
            cname = st.text_input("Enter the container name or id")
            iname = st.text_input("Enter the image name to give")
            if cname and iname:
                    st.code(rrc(f"docker commit {cname} {iname}"))

        q = st.button("Push a image")
        if q:
            imgname = st.text_input("Enter image name")
            if imgname:
                st.code(rrc(f"docker push {imgname}"))

        r = st.button("List all docker volumes")
        if r:
            st.code(rrc("docker volume ls"))

        s = st.button("Docker network details")
        if s:
            st.code(rrc("docker network ls"))

###############################################################################################################
#                    Social media part
###############################################################################################################

elif st.session_state.page == "Social Media":
    st.header("📱 Social Media Dashboard")
    st.write("Here is your Dashboard to make it easier to access ...")

    st.markdown("<h1 style=text-align: center; color: rgb(19, 127, 238);'>1. Whastapp massage sender</h1>", unsafe_allow_html=True)

    number = st.text_input("Enter recevier's phone number (with countary code) ")
    massage = st.text_input("Enter massage ")
    t1 = st.selectbox("select hour", [i for i in range(24)])
    t2 = st.selectbox("select minute ", [j for j in range(60)])

    if st.button("send massage"):
        if number and massage:
            try:
                pywhatkit.sendwhatmsg(number, massage, t1, t2,20,True, 15)
                st.success("message sent successfully")
            except Exception as e:
                st.error(f"Failed to sent massage: {e}")
        else:
            (st.error("Please enter both phone number and message."))

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>2. Email sender</h1>", unsafe_allow_html=True)

    load_dotenv(dotenv_path="E:\Important\Personal\one.env")

    From = os.getenv("Email_sender")
    password = os.getenv("Email_app_password")

    Sub = st.text_input("Enter subject:")
    To = st.text_input("Enter receiver's email:")
    msg =  st.text_input("Enter message:")

    text = f"Subject: {Sub}\n\n{msg}"

    if st.button("Send Email"):
        try:
            with smtplib.SMTP("smtp.gmail.com",587) as server:
                server.starttls()
                server.login(From,password="your app password")
                server.sendmail(from_addr=From,to_addrs=To, msg=text)
            st.success("Email sent successfully!")
        except Exception as e:
            st.error(f"Failed to send email: {e}")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>3. Twilio SMS Sender</h1>", unsafe_allow_html=True)

    load_dotenv(dotenv_path="E:\Important\Personal\one.env")
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    twilio_number = os.getenv('TWILIO_FROM_NUMBER')
    default_reciver = os.getenv('TWILIO_TO_NUMBER')

    reciver = st.text_input("Recipient Phone Number", value=default_reciver or "")
    message_body = st.text_area("Your Message", height=100)

    if st.button("Send SMS"):
        if not all([account_sid, auth_token, twilio_number]):
            st.error(" Missing Twilio credentials in .env file.")
        elif not reciver or not message_body.strip():
            st.warning(" Please fill all fields.")
        else:
            try:
                client = Client(account_sid, auth_token)
                message = client.messages.create(
                    body=message_body,
                    from_=twilio_number,
                    to=reciver
                )
                st.success(f" Message sent successfully! SID: {message.sid}")
            except Exception as e:
                st.error(f" Failed to send message: {str(e)}")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>4. Twilio Voice call maker</h1>", unsafe_allow_html=True)

    load_dotenv()

    account_sid = os.getenv("Your twilio account SID")
    auth_token = os.getenv("Twilio auth tocken")

    from_number = os.getenv("Twilio phone number")

    st.markdown("Send a **voice call** with your custom message using Twilio.")

    reciver = st.text_input("Recipient Number (with country code)", "+91")
    message_text = st.text_area("Message to Speak", "Hello! This is a test voice call from Streamlit app.")

    if st.button(" Make Call"):
        if not all([account_sid, auth_token, from_number, reciver]):
            st.error("Missing Twilio credentials or phone number.")
        elif not message_text.strip():
            st.warning("Please enter a message to speak.")
        else:
            try:
                client = Client(account_sid, auth_token)

                call = client.calls.create(
                    twiml=f'<Response><Say voice="alice">{message_text}</Say></Response>',
                    to=reciver,
                    from_=from_number
                )

                st.success(f" Call initiated! SID: {call.sid}")

                latest_call = client.calls(call.sid).fetch()
                st.subheader(" Call Details")
                st.text(f"Status      : {latest_call.status}")
                st.text(f"Start Time  : {latest_call.start_time}")
                st.text(f"End Time    : {latest_call.end_time}")
                st.text(f"To          : {latest_call.to}")
                st.text(f"From        : {latest_call._from}")
                st.text(f"Duration    : {latest_call.duration} seconds")

                if hasattr(latest_call, "error_code") and latest_call.error_code:
                    st.error(f" Error Code: {latest_call.error_code}")
                else:
                    st.success(" No error code  call successful or in progress.")

            except Exception as e:
                st.error(f" Failed to make the call: {str(e)}")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>5. Instagram post maker</h1>", unsafe_allow_html=True)
    if st.button("Upload Post"):

        bot = Bot()

        id = st.text_input("Enter your instagram id or username")
        password = st.text_input("Enter yuor instagram password", type = "password")
        bot.login(username = id, password = password)
        pth = st.text_input("Enter your image path with extension")
        image_path = f"{pth}"
        caption = st.text_area("Enter your caption here", height = 100)
        bot.upload_photo(image_path, caption = caption)
        bot.logout()

# ######################################
#       Python automation part
# ######################################
elif st.session_state.page == "Python automation":
    st.header("Python Automation Dashboard")
    st.write("Here is your Python automation content...")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>1. Search google and show links</h1>", unsafe_allow_html=True)
    query = st.text_input(" Search Google for:")
    if st.button(" Show Results"):
        try:
            results = list(search(query, num_results=5))
            st.markdown("###  Top 5 Results:")
            for r in results:
                st.markdown(f"-  [{r}]({r})")
        except Exception as e:
            st.error(f" Google search failed: {e}")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>2. Generate Digital image</h1>", unsafe_allow_html=True)
    st.markdown(" Click below to generate a random digital image")
    if st.button(" Generate Image"):
        arr = np.random.randint(0, 256, (256, 256, 3), dtype=np.uint8)
        img = Image.fromarray(arr)
        st.image(img, caption=" Random Digital Image", use_column_width=True)

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>3. Swap Faces in Two Images</h1>", unsafe_allow_html=True)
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
            st.warning(" Please upload both images first for further process.")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>4. Check ram uses</h1>", unsafe_allow_html=True)
    if st.button("Check Ram uses"):
            st.info("Fetching system memory details...")
            ram = psutil.virtual_memory()
            col1, col2, col3 = st.columns(3)
            col1.metric(" Total RAM (GB)", f"{ram.total / (1024 ** 3):.2f}")
            col2.metric(" Available RAM (GB)", f"{ram.available / (1024 ** 3):.2f}")
            col3.metric(" RAM Usage (%)", f"{ram.percent}%")

# ##########################################
#         Machine Learning part
# ##########################################
elif st.session_state.page == "Machine Learning":
    st.markdown("<h2 style='text-align: center; color:#738fa7;'>Machine Learning</h2>", unsafe_allow_html=True)
    st.header("🤖 Machine Learning Dashboard")
    st.write("Here is Machine learning based content...")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>1. Linear Regression</h1>", unsafe_allow_html=True)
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

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>2. Visualize Activation Functions</h1>", unsafe_allow_html=True)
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

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>3. Data Imputation</h1>", unsafe_allow_html=True)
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

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>4. LLM Structure</h1>", unsafe_allow_html=True)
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

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>5. Weather Prediction Model</h1>", unsafe_allow_html=True)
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

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#               GitHub part
# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
elif st.session_state.page == "GitHub":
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

        def run_git(crd):
            """Helper to run git commands in WSL"""
            try:
                result = subprocess.check_output(
                    ["wsl", crd],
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

        elif git_task == "Fork + Clone + Instructions":
            st.markdown("""
            ###  GitHub Fork + Pull Request Workflow

            1. **Fork a repository** via GitHub  
            2. Clone it locally:  
            ```bash
            git clone https://github.com/Rajesh-8124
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
            5. Open a **Pull Request** from GitHub’s web interface
            """)

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
#                    FullStack part
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
elif st.session_state.page == "FullStack Web":
    st.markdown("<h2 style='text-align: center; color:#B4F8C8;'>Full Stack Web</h2>", unsafe_allow_html=True)
    st.subheader(" Web Development Snippets")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>1. Capture Image</h1>", unsafe_allow_html=True)
    st.markdown("### Click picture")
    img_file = st.camera_input("Capture an image")

    if img_file:
        save_path = f"captured_image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        with open(save_path, "wb") as f:
            f.write(img_file.getbuffer())

        st.success(f" Image saved at: {os.path.abspath(save_path)}")
        st.image(save_path, caption="Captured Image")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>2. Record Video</h1>", unsafe_allow_html=True)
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
    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>3. Search Google & Display Links</h1>", unsafe_allow_html=True)
    word = st.text_input("Enter a name or keyword to search:")

    if st.button("Search"):
        if word:
            with DDGS() as ddgs:
                result = ddgs.text(word, max_results=5)
            st.markdown("### Top Search Links:")
            for r in result:
                st.markdown(f"- [{r['title']}]({r['href']})")
        else:
            st.warning(" Please enter a keyword.")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>4. ChatGPT Text Prompt & Response</h1>", unsafe_allow_html=True)
    st.markdown("### ChatGPT Text Response ")

    gpt_prompt = st.text_area("Enter your prompt:")

    if st.button("Generate Response"):
        if gpt_prompt:

            client = genai.configure(api_key="AIzaSyBcaSAM_AsYpUqsdjpZdZt6w61v2ZPS0Ag")

            model = genai.GenerativeModel("gemini-2.5-flash")
            response = model.generate_content(gpt_prompt)

            st.success("### GPT Response:")
            st.write(response.text)
        else:
            st.warning("Please enter prompt.")

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>5. Voice Prompt to Gemini</h1>", unsafe_allow_html=True)
    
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
        client = genai.Client(api_key="AIzaSyBcaSAM_AsYpUqsdjpZdZt6w61v2ZPS0Ag")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=speech_text
        )

        st.success("### Gemini Response:")
        st.write(response.text)

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>6. ChatGPT Prompt to Image</h1>", unsafe_allow_html=True)
    st.markdown("### Prompt → Image Generator ")

    prompt = st.text_input("Describe the image you want to generate:")

    if st.button("Generate Image"):
        if prompt.strip():
            try:             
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

# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#                AWS Automaton
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
elif st.session_state.page =="AWS Automation":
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

# other oprwevjecbolqkwedh
# &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
else:
    st.markdown("<h1 style='text-align: center; color: rgb(18, 127, 230);'>Welcome</h1>", unsafe_allow_html=True)

    st.subheader("Rajesh kumar's streamlit dashboard",divider = "rainbow")

    user = st.text_input("Enter the user name")
    ip = st.text_input("Enter your ip address", placeholder="eg. 192.128.332.32")
    password = st.text_input("Enter your account password")

    
    if "ssh_client" not in st.session_state:
        st.session_state.ssh_client = None

    if st.button("Connect"):
        if not user or not ip or not password:
            st.warning(" Please fill the all ssh details.")
        else:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            try:
                ssh.connect(ip, username=user, password=password, timeout =10)
                st.session_state.ssh_client = ssh
                st.success(f"Connected to {ip} as {user}")
            except Exception as e:
                st.error(f"SSH connection fsiled: {e}")
                st.session_state.ssh_client = None