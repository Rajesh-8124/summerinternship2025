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

st.set_page_config(
    page_title = "Projects",
    page_icon = "🛠️",
    layout="wide",
)

def rrc(cmd):
    if"ssh_client" not in st.session_state or st.session_state.ssh_client is None:
        return "Not connected to any SSH session."
    try:
        one, two, three = st.session_state.ssh_clientexec_command(finalcommand)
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
if st.sidebar.button("M.L."):
    st.session_state.page = "ML"
if st.sidebar.button("Agentic AI"):
    st.session_state.page = "Agentic AI"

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
        if k:
            cname = st.text_input("Enter the container name or id")
            if cname:
                st.code(rrc(f"docker rm {cname}"))

        n = st.button("View container logs")
        if k:
            cname = st.text_input("Enter the container name or id")
            if cname:
                st.code(rrc(f"docker logs {cname}"))

        o = st.button("Remove a image")
        if k:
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
    bot = Bot()

    id = st.text_input("Enter your instagram id or username")
    password = st.text_input("Enter yuor instagram password", type = "password")
    bot.login(username = id, password = password)
    pth = st.text_input("Enter your image path with extension")
    image_path = f"{pth}"
    caption = st.text_area("Enter your caption here", height = 100)
    bot.upload_photo(image_path, caption = caption)
    bot.logout()

    st.markdown("<h1 style=text-align: centerl color: rgb(19, 127, 238);'>4. Twilio Voice call maker</h1>", unsafe_allow_html=True)

elif st.session_state.page == "ML":
    st.header("🤖 Machine Learning Dashboard")
    st.write("Here is your ML content...")
elif st.session_state.page == "Agentic AI":
    st.header("🧠 Agentic AI Dashboard")
    st.write("Here is your Agentic AI content...")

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