# UiPath Data Analytics Automation

**UiPath Studio | Robotic Process Automation (RPA) | Python | Browser Automation | Outlook**

## Overview

I learnt UiPath through the Programming for Data Analytics (ST1510) module at Singapore Polytechnic. The practical exercises introduced me to how RPA can be used to collect datasets, execute Python scripts and automate parts of the reporting process.

This repository documents four saved workflows from my coursework, including the activities configured in UiPath and the automation concepts behind them.

## Workflow Overview

![Reconstructed workflow diagrams](diagrams/recovered_workflows.png)

The diagram was reconstructed from the original UiPath `Main.xaml` files. Each row represents a separate coursework workflow, rather than a single connected production pipeline.

## 1. Browser Automation and Data Collection

### Graduate Employment Survey

The `RPA for Python` workflow was configured to open the Graduate Employment Survey on Data.gov.sg using Chrome and click the CSV download button.

![Recorded Graduate Employment Survey download target](screenshots/graduate_survey_download_target.png)

### Job-related Datasets

The `Jobs` workflow contains browser activities targeting the download icons on two Kaggle dataset pages:

- [LinkedIn Job Postings (2023–2024)](https://www.kaggle.com/datasets/arshkon/linkedin-job-postings)
- [Job Dataset](https://www.kaggle.com/datasets/ravindrasinghrana/job-description-dataset)

| LinkedIn job postings | Job Dataset |
| --- | --- |
| ![Recorded LinkedIn postings download target](screenshots/linkedin_jobs_download_target.png) | ![Recorded Job Dataset download target](screenshots/job_dataset_download_target.png) |

These screenshots were recovered from UiPath's saved design-time target images. They show the selected browser elements, not proof that downloads completed.

## 2. Python Integration and Reporting

The `PythonAutomate` workflow contains four sequential activities:

1. **Start Process** — launch a Python script synchronously.
2. **Read Text File** — read the script's expected output into a variable.
3. **Message Box** — display the retrieved result.
4. **Send Outlook Desktop Mail Message** — configure an email using the result and a Graduate Employment Survey CSV attachment.

The `Practical8Automate` workflow contains two activities: running a separate Python script synchronously and preparing an Outlook email. The saved email activity does not contain a configured attachment.

These exercises introduced me to combining low-code automation with Python scripts and desktop applications.

## Business Applications

- Automating repetitive data collection and file downloads.
- Connecting existing Python scripts to an RPA workflow.
- Reducing manual steps in preparing and distributing reports.
- Supporting process improvement across different business functions.

## What I Learnt

I learnt how UiPath uses activities and sequences to automate tasks across different applications. I also gained exposure to browser targeting, synchronous Python execution, reading output files and configuring automated emails.

What I found interesting was how UiPath allows different tasks to be connected without having to write code for every step. Together with my separate Prefect automation project, this coursework helped me understand different approaches to automating data analytics and reporting.

## Limitations and Future Improvements

This is a coursework portfolio case study. The original workflow configurations and recorded browser targets were recovered, but the referenced Python scripts, generated charts and email delivery records were not available in the recovered files. The workflows have not been rerun for this repository.

Future improvements include restoring the Python scripts, using configurable file paths, adding error handling and validating the complete workflow with a test email.

## Academic Context and Data Availability

Based on Programming for Data Analytics (ST1510), Singapore Polytechnic. This repository contains a reconstructed workflow diagram and selected screenshots from the saved UiPath projects. Original teaching materials, datasets, personal file paths, email addresses and raw project archives are not included.

## Author

**Lo Xin Yi**  
Diploma in Applied AI & Analytics, Singapore Polytechnic

[LinkedIn](https://www.linkedin.com/in/loxinyi) | [GitHub](https://github.com/loxinyi)
