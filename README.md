\# StudyPilot AI – AI-Powered Student Productivity Assistant



StudyPilot AI is an AI-powered student productivity application designed to help students organize their academic activities, manage tasks, plan study schedules, and improve their productivity through an interactive dashboard.



The application integrates Google's Gemini AI to provide intelligent study-planning assistance.



\## Features



\- \*\*Dashboard:\*\* Centralized interface for accessing student productivity features.

\- \*\*AI Study Planner:\*\* AI-powered study planning assistance using Google Gemini.

\- \*\*Task Manager:\*\* Organize and manage academic tasks.

\- \*\*Reminder System:\*\* Manage study reminders and deadlines.

\- \*\*Study Timer:\*\* Dedicated timer for study sessions.

\- \*\*User Profile:\*\* Manage student profile information and profile pictures.

\- \*\*Database Management:\*\* Store application data using SQLite.

\- \*\*Interactive UI:\*\* Customized interface with CSS styling.



\## Technologies Used



| Category | Technologies |

|---|---|

| Programming Language | Python |

| Frontend | Streamlit, HTML/CSS |

| AI Integration | Google Gemini API |

| Database | SQLite |

| Data Processing | Pandas |

| Data Visualization | Plotly |

| Image Processing | Pillow |

| Deployment Support | Docker |

| Version Control | Git and GitHub |



\## Project Structure



```text

StudyPilotAI/

│

├── app.py

├── database.py

├── gemini\_agent.py

├── style.css

├── requirements.txt

├── Dockerfile

├── .dockerignore

├── .gitignore

│

└── modules/

&#x20;   ├── dashboard\_page.py

&#x20;   ├── planner\_page.py

&#x20;   ├── profile\_page.py

&#x20;   ├── reminder\_page.py

&#x20;   ├── task\_manager\_page.py

&#x20;   └── timer\_page.py

```



\## Installation and Setup



\### 1. Clone the Repository



```bash

git clone https://github.com/kandrathiharshaupani/StudyPilotAI.git

```



\### 2. Navigate to the Project Folder



```bash

cd StudyPilotAI

```



\### 3. Create a Virtual Environment



```bash

python -m venv venv

```



\### 4. Activate the Virtual Environment



For Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 5. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 6. Configure Gemini API Key



Set your Gemini API key as an environment variable.



For Windows PowerShell:



```powershell

$env:GEMINI\_API\_KEY = "YOUR\_GEMINI\_API\_KEY"

```



Replace the placeholder with your actual API key.



Never upload your API key to GitHub.



\### 7. Run the Application



```bash

streamlit run app.py

```



The application will open in your default web browser.



\## Database



StudyPilot AI uses SQLite for local data storage.



The database is initialized automatically when the application starts. The database file is created locally and is excluded from Git tracking.



\## Future Enhancements



\- Enhanced AI-powered personalized study recommendations.

\- Advanced academic progress tracking.

\- Improved analytics and productivity insights.

\- Additional student-focused productivity features.



\## Author



\*\*Kandrathi Harshaupani\*\*



B.Tech – Computer Science and Engineering



GitHub: https://github.com/kandrathiharshaupani



\---



\*StudyPilot AI – Plan Smarter. Study Better. Stay Productive.\*

