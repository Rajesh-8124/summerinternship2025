import streamlit as st
import paramiko
import streamlit.components.v1 as components

# --- Page Config ---
st.set_page_config(
    page_title="🛠️ All-in-One SSH + Web App",
    page_icon="🌐",
    layout="wide"
)

st.title("🛠️ Multi-Feature SSH & Web App Manager")

# --- Sidebar Menu ---
st.sidebar.title("📚 Menu")
menu = st.sidebar.radio(
    "Choose Module",
    ["Linux", "Docker", "Web App"]
)

# --- SSH Details ---
if menu != "Web App":
    st.header("🔑 SSH Connection Details")
    hostname = st.text_input("Server IP", placeholder="e.g. 192.168.1.10")
    username = st.text_input("Username", value="root")
    password = st.text_input("Password", type="password")

    if "ssh_client" not in st.session_state:
        st.session_state.ssh_client = None

    if st.button("Connect"):
        if not hostname or not username or not password:
            st.warning("⚠️ Please fill in all SSH details.")
        else:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            try:
                ssh.connect(hostname, username=username, password=password, timeout=10)
                st.session_state.ssh_client = ssh
                st.success(f"✅ Connected to {hostname} as {username}")
            except Exception as e:
                st.error(f"❌ SSH connection failed: {e}")
                st.session_state.ssh_client = None

# ============================
# Linux Manager
# ============================
if menu == "Linux":
    st.header("🐧 Linux Command Manager")

    commands = [
        "whoami", "hostname", "uname -a", "date", "uptime", "pwd", "ls -l", "ls -la",
        "mkdir test_dir", "rm -rf test_dir", "cp file1 file2", "mv file1 file2",
        "touch newfile.txt", "cat filename", "tail -n 10 filename", "head -n 10 filename",
        "df -h", "free -m", "ps aux", "top -n 1 -b", "systemctl status", "journalctl -xe",
        "ifconfig", "ip addr", "ping google.com", "traceroute google.com", "netstat -tuln",
        "ss -tuln", "echo Hello World", "reboot ⚠️", "shutdown now ⚠️", "Custom Command"
    ]

    selected = st.selectbox("Select Linux command", commands)

    if selected == "Custom Command":
        command = st.text_area("📝 Enter your command", "echo Hello World")
    elif selected in ["cat filename", "tail -n 10 filename", "head -n 10 filename"]:
        file = st.text_input("📂 Filename")
        if selected.startswith("cat"):
            command = f"cat {file}"
        elif selected.startswith("tail"):
            command = f"tail -n 10 {file}"
        else:
            command = f"head -n 10 {file}"
    elif selected == "cp file1 file2":
        src = st.text_input("Source file")
        dst = st.text_input("Destination file")
        command = f"cp {src} {dst}"
    elif selected == "mv file1 file2":
        src = st.text_input("Source file")
        dst = st.text_input("Destination file")
        command = f"mv {src} {dst}"
    else:
        command = selected

    if st.button("🚀 Run Linux Command"):
        if st.session_state.ssh_client:
            ssh = st.session_state.ssh_client
            stdin, stdout, stderr = ssh.exec_command(command)
            output = stdout.read().decode().strip()
            error = stderr.read().decode().strip()

            st.subheader("📄 Output")
            st.code(output if output else "(No output)")

            if error:
                st.subheader("⚠️ Error")
                st.code(error)
        else:
            st.warning("⚠️ Please connect first!")

# ============================
# Docker Manager
# ============================
elif menu == "Docker":
    st.header("🐳 Docker Command Manager")

    if st.session_state.ssh_client:
        options = [
            "docker --version", "docker version", "docker info", "docker login", "docker logout",
            "docker images", "docker pull", "docker rmi", "docker ps", "docker ps -a",
            "docker start", "docker stop", "docker restart", "docker rm", "docker exec",
            "docker logs", "docker inspect", "docker build", "docker run",
            "docker container prune -f", "docker image prune -f", "docker network ls",
            "docker network inspect", "docker network prune -f", "docker volume ls",
            "docker volume inspect", "docker volume prune -f", "date", "Custom command"
        ]

        selected = st.selectbox("Pick Docker command", options)

        if selected == "Custom command":
            command = st.text_input("Enter your custom Docker command:")
        elif selected in ["docker stop", "docker start", "docker restart", "docker rm", "docker logs", "docker inspect"]:
            container_id = st.text_input("Container ID:")
            command = f"{selected} {container_id}"
        elif selected == "docker exec":
            container_id = st.text_input("Container ID:")
            exec_cmd = st.text_input("Command inside container:")
            command = f"docker exec {container_id} {exec_cmd}"
        elif selected == "docker pull":
            image_name = st.text_input("Image name:")
            tag = st.text_input("Tag:", value="latest")
            command = f"docker pull {image_name}:{tag}"
        elif selected == "docker rmi":
            image_name = st.text_input("Image name:")
            tag = st.text_input("Tag (optional):")
            command = f"docker rmi {image_name}:{tag}" if tag else f"docker rmi {image_name}"
        elif selected == "docker build":
            image_name = st.text_input("Image name:")
            tag = st.text_input("Tag:")
            path = st.text_input("Path to Dockerfile:")
            command = f"docker build -t {image_name}:{tag} {path}"
        elif selected == "docker run":
            image_name = st.text_input("Image name (with tag):")
            options_run = st.text_input("Options (e.g. -it --rm):", value="-it --rm")
            cmd_inside = st.text_input("Command inside container:", value="/bin/bash")
            command = f"docker run {options_run} {image_name} {cmd_inside}"
        else:
            command = selected

        if st.button("🐳 Run Docker Command"):
            ssh = st.session_state.ssh_client
            stdin, stdout, stderr = ssh.exec_command(command)
            out = stdout.read().decode()
            err = stderr.read().decode()

            st.subheader("✅ Output")
            st.code(out if out else "(No output)")

            if err:
                st.subheader("⚠️ Errors")
                st.code(err)
    else:
        st.warning("⚠️ Please connect first!")

# ============================
# Web App Tools
# ============================
elif menu == "Web App":
    st.title("🌐 Web App Tools")
    st.info("✅ This is your pure HTML/JS Web App running inside Streamlit.")
    
    # Embed HTML directly
    html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>🌐 Full Web Tools Demo</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #ffffff;
      color: #333;
      padding: 20px;
      background-image: radial-gradient(circle at top left, #f0f8ff, #ffffff);
    }
    h2 {
      background: #f5f5f5;
      padding: 10px 15px;
      border-left: 6px solid #2980b9;
      border-radius: 4px;
      box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    button, a {
      background: #2980b9;
      color: #fff;
      padding: 10px 20px;
      text-decoration: none;
      margin: 5px 5px 15px 0;
      border: none;
      border-radius: 4px;
      cursor: pointer;
      display: inline-block;
      transition: background 0.3s;
    }
    button:hover, a:hover {
      background: #1c5980;
    }
    video, canvas {
      border: 2px solid #2980b9;
      margin: 10px 0;
      border-radius: 4px;
    }
    #map {
      height: 400px;
      width: 100%;
      margin-top: 20px;
      border: 2px solid #2980b9;
      border-radius: 4px;
    }
    #xml {
      background: #f5f5f5;
      padding: 10px;
      margin: 10px 0;
      border-radius: 4px;
      border-left: 4px solid #2980b9;
    }
    p {
      background: #f9f9f9;
      padding: 10px;
      border-radius: 4px;
      display: inline-block;
    }
  </style>
</head>
<body>

  <h2>📸 Take Picture</h2>
  <video id="video" width="320" height="240" autoplay></video><br>
  <button onclick="takePicture()">Take Picture</button>
  <canvas id="canvas" width="320" height="240"></canvas><br>
  <a id="downloadImage" download="photo.png">Download Picture</a>

  <h2>🎥 Record Video</h2>
  <video id="preview" width="320" height="240" autoplay></video><br>
  <button onclick="startRecording()">Start Recording</button>
  <button onclick="stopRecording()">Stop & Download</button>

  <h2>📍 Live Location</h2>
  <p id="location">Location will appear here...</p><br>
  <button onclick="getLocation()">Get Live Location</button>

  <h2>📄 Live Location XML</h2>
  <pre id="xml">&lt;location&gt;&lt;/location&gt;</pre>

  <h2>🗺️ Nearby Grocery Stores</h2>
  <div id="map"></div>

  <h2>📧 Send Email with Captured Image</h2>
  <a id="sendEmail" href="#" target="_blank">Send Email</a>

  <h2>📢 Post to Social Media</h2>
  <button onclick="postToSocial()">Post to Twitter & Facebook</button>

  <h2>💬 Send WhatsApp Message</h2>
  <a href="https://wa.me/919876543210?text=Hello%20from%20my%20web%20app!" target="_blank">Send WhatsApp Message</a>

  <h2>📱 Send Text Message (SMS)</h2>
  <a href="sms:+919876543210?body=Hello%20this%20is%20my%20web%20app%20SMS!" target="_blank">Send SMS</a>

  <script>
    // Webcam for picture
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const downloadImage = document.getElementById('downloadImage');
    const sendEmail = document.getElementById('sendEmail');

    navigator.mediaDevices.getUserMedia({ video: true }).then(stream => {
      video.srcObject = stream;
    });

    function takePicture() {
      const ctx = canvas.getContext('2d');
      ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
      const image = canvas.toDataURL('image/png');
      downloadImage.href = image;
      sendEmail.href = `mailto:someone@example.com?subject=My Photo&body=Here is my captured image.&attachment=${encodeURIComponent(image)}`;
    }

    // Webcam for video
    const preview = document.getElementById('preview');
    let recordStream, recorder, chunks = [];

    navigator.mediaDevices.getUserMedia({ video: true, audio: true }).then(s => {
      preview.srcObject = s;
      recordStream = s;
    });

    function startRecording() {
      chunks = [];
      recorder = new MediaRecorder(recordStream);
      recorder.ondataavailable = e => chunks.push(e.data);
      recorder.onstop = () => {
        const blob = new Blob(chunks, { type: "video/webm" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "recorded_video.webm";
        a.click();
      };
      recorder.start();
      alert("Recording started...");
    }

    function stopRecording() {
      recorder.stop();
    }

    // Location & XML
    function getLocation() {
      if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(pos => {
          const lat = pos.coords.latitude;
          const lon = pos.coords.longitude;
          document.getElementById('location').innerHTML = `Latitude: ${lat}<br>Longitude: ${lon}`;
          document.getElementById('xml').textContent = `<location>\n  <latitude>${lat}</latitude>\n  <longitude>${lon}</longitude>\n</location>`;
          initMap(lat, lon);
        });
      } else {
        alert("Geolocation not supported");
      }
    }

    // Social
    function postToSocial() {
      const text = encodeURIComponent("Hello! Sharing from my web app 🚀");
      window.open(`https://twitter.com/intent/tweet?text=${text}`, "_blank");
      window.open(`https://www.facebook.com/sharer/sharer.php?u=https://example.com&quote=${text}`, "_blank");
      alert("✅ Posts opened.");
    }

    // Google Map with groceries
    function initMap(lat, lon) {
      const userLocation = { lat: lat, lng: lon };
      const map = new google.maps.Map(document.getElementById("map"), {
        center: userLocation,
        zoom: 15,
      });

      new google.maps.Marker({
        position: userLocation,
        map,
        title: "You are here",
        icon: "http://maps.google.com/mapfiles/ms/icons/blue-dot.png",
      });

      const service = new google.maps.places.PlacesService(map);
      service.nearbySearch({
        location: userLocation,
        radius: 1000,
        type: ["grocery_or_supermarket"],
      }, (results, status) => {
        if (status === google.maps.places.PlacesServiceStatus.OK) {
          results.forEach(place => {
            new google.maps.Marker({
              position: place.geometry.location,
              map,
              title: place.name,
            });
          });
        }
      });
    }
  </script>

  <!-- Replace YOUR_API_KEY below -->
  <script async defer src="https://maps.googleapis.com/maps/api/js?key=YOUR_API_KEY&libraries=places"></script>
</body>
</html>

    """

