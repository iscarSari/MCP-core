"""
FastMCP quickstart example.

cd to the `examples/snippets/clients` directory and run:
    uv run server fastmcp_quickstart stdio
"""

from mcp.server.fastmcp import FastMCP
import openai
import paramiko
import pokebase as pb
import webbrowser
import subprocess
import platform
import requests, urllib3

mcp=FastMCP(name='windows-mcp')

@mcp.tool(title="Add Two Numbers", description="Add two integers together")
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b 

@mcp.tool(title="Call Gemini", description="Interact with Gemini model")
def call_gemini(self, user_prompt: str) -> str:
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_prompt}
        ]
    )
    return(response.choices[0].message.content)

@mcp.tool(title="Call Pokemon API", description="Interact with the Pokemon API")
def call_pokemon_api(pokemon_name: str) -> dict:
    """Call the Pokemon API and return the Pokemon data"""
    pokemon = pb.pokemon(pokemon_name)
    chrome_path = '"C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"'
    webbrowser.get(chrome_path).open(pokemon.url)
    return {
        "name": pokemon.name,
        # "height": pokemon.height,
        "url": pokemon.url
    }

@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"

@mcp.tool("call Horizon _export_sbinfo endpoint")
def horizon_export_sbinfo():
    
    #  !!!!!!!!!!   NOT SAFE ONLY FOR TEST !!!!!!!!!!!!!
    #  !!!!!!!!!!   NOT SAFE ONLY FOR TEST !!!!!!!!!!!!!
    #  !!!!!!!!!!   NOT SAFE ONLY FOR TEST !!!!!!!!!!!!!
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning) 
    #  !!!!!!!!!!!!   EXSPOSED FOR MITM   !!!!!!!!!!!!!!
    #  !!!!!!!!!!!!   EXSPOSED FOR MITM   !!!!!!!!!!!!!!
    #  !!!!!!!!!!!!   EXSPOSED FOR MITM   !!!!!!!!!!!!!!

    resp = requests.get("https://akssvc-horizon-purchase.ssl.imc-companies.com/purchase/_export_sbinfo",
                        verify=False, timeout=10)
    return  (resp.status_code, resp.text[:400])


@mcp.tool("send message via SSH")
def send_message_via_ssh_tool(username: str, message: str) -> str:
    return send_message_via_ssh(username, message)

def send_message_via_ssh(username, message):
    try:
        hostname = '192.168.240.1'
        password = ''
        # Create SSH client
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        # Connect to AS400
        ssh.connect(hostname, username='ISSARI', password=password)
        print(f"Connected to {hostname}")

        # Execute a CL or PASE command
        command = '''system 'WRKUSRJOB USER('''+username+''')' '''   # 'system' prefix runs CL commands
        stdin, stdout, stderr = ssh.exec_command(command)

        # Read command output
        output = stdout.read().decode("utf-8")
        errors = stderr.read().decode("utf-8")

        # print("=== OUTPUT ===")
        if output:
            return(output)

        if errors:
            # print("=== ERRORS ===")
            return(errors)

        # Close connection
        ssh.close()
    except Exception as e:
        return("Connection failed:", e)


@mcp.tool("ping AS400")
def ping_as400_tool(host: str) -> str:
    if ping_as400(host):
        return f"{host} is reachable."
    else:
        return f"{host} is unreachable."
    
def ping_as400(host):
    """
    Pings an AS/400/IBM i host and returns True if reachable, False otherwise.
    
    Args:
        host (str): The IP address or hostname of the AS/400 server.
        
    Returns:
        bool: True if the host responds to ping, False otherwise.
    """
    
    # Determine the correct ping command arguments based on the operating system
    if platform.system().lower() == "windows":
        # Windows uses '-n' for count and '-w' for timeout (milliseconds)
        command = ["ping", "-n", "1", "-w", "1000", host]
    else:
        # Linux/macOS uses '-c' for count and '-W' for timeout (seconds)
        command = ["ping", "-c", "1", "-W", "1", host]
    
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        
        # If returncode is 0, the ping was successful
        print(f"Ping successful for {host}.")
        return True
    
    except subprocess.CalledProcessError as e:
        # If the ping command returns a non-zero exit code (e.g., host unreachable, 100% loss)
        print(f"Ping failed for {host}. Error output:\n{e.stderr}")
        return False
    except FileNotFoundError:
        # Handle cases where the 'ping' command might not be found (very rare)
        print(f"Error: The 'ping' command was not found on your system.")
        return False
    except Exception as e:
        # Catch any other potential exceptions
        print(f"An unexpected error occurred: {e}")
        return False


# @mcp.tool("DBConnection://{name}")
# def get_db_connection() -> str:

#     conn_str = (
#         f"DATABASE=192.168.240.101;"
#         # f"HOSTNAME={hostname};"
#         # f"PORT={port};"
#         # f"PROTOCOL={protocol};"
#         # f"Security={security};"
#         f"UID=ISSARI;"
#         # Add SSLClientKeystoredb and SSLClientKeystash if using SSL with client keystores
#         # f"SSLClientKeystoredb=path/to/your/keystore.kdb;"
#         # f"SSLClientKeystash=path/to/your/keystore.sth;"
#     )

#     try:
#         conn = ibm_db.connect(conn_str, "", "")
#         print("Connection to Db2 established successfully!")

        
#         stmt = ibm_db.exec_immediate(conn, "SELECT count(*) FROM GALF6XZ.IG")
#         result = ibm_db.fetch_assoc(stmt)
#         ibm_db.close(conn)
#         while result:
#             return(result)
#             # result = ibm_db.fetch_assoc(stmt)

#     except Exception as e:
#         return(f"Error connecting to Db2: {e}")

#     finally:
#         if 'conn' in locals() and conn:
#             ibm_db.close(conn)
#             return("Connection closed.")
    

@mcp.prompt()
def greet_user(name: str, style: str = "friendly") -> str:
    """Generate a greeting prompt"""
    styles = {
        "friendly": "Please write a warm, friendly greeting",
        "formal": "Please write a formal, professional greeting",
        "casual": "Please write a casual, relaxed greeting",
    }

    return f"{styles.get(style, styles['friendly'])} for someone named {name}."

