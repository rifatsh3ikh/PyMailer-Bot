# PyMailer-Bot

PyMailer Bot is a user-friendly desktop application for sending bulk emails. Built with Python and CustomTkinter, it provides a clean interface to manage recipients, compose messages, add attachments, and send emails via any SMTP server.

## Features

- **Modern GUI**: Clean and intuitive interface powered by `customtkinter`.
- **SMTP Configuration**: Set up your sender details including name, email, app password, and SMTP server.
- **Bulk Recipient Management**: Add recipients manually (comma-separated), or load a list of emails from a `.txt` or `.csv` file.
- **File Attachments**: Easily attach a single file to all outgoing emails.
- **Asynchronous Sending**: Emails are sent in a separate thread, keeping the application responsive.
- **Real-time Status**: A status bar shows the progress of the email sending process.

## Prerequisites

- Python 3.6+
- An SMTP-enabled email account.
- **For Gmail users:** You must use an **App Password** instead of your regular account password due to Google's security policies. You can generate an App Password in your Google Account settings.

## Installation

1.  Clone the repository:
    ```sh
    git clone https://github.com/rifatsh3ikh/pymailer-bot.git
    ```

2.  Navigate to the project directory:
    ```sh
    cd pymailer-bot
    ```

3.  Install the required library:
    ```sh
    pip install customtkinter
    ```

## Usage

1.  Run the application:
    ```sh
    python main.py
    ```

2.  **Fill in Sender Details**:
    - **Name**: Your name, as it will appear to recipients.
    - **Email**: Your full email address (e.g., `your@gmail.com`).
    - **Password**: Your email account's **App Password**.
    - **SMTP**: The SMTP server address (pre-filled with `smtp.gmail.com`).

3.  **Add Recipients**:
    - Enter one or more email addresses in the input field, separated by commas, and click **Add**.
    - Alternatively, click **Load File** to import a list of emails from a `.txt` or `.csv` file (one email per line).
    - Use the **Clear** button to remove all recipients from the list.

4.  **Compose Your Email**:
    - Fill in the **Subject** and the message body in the large text box.

5.  **Attach a File (Optional)**:
    - Click **Attach File** to select a file from your computer. The filename will appear next to the button.

6.  **Send Emails**:
    - Click the **Send Emails** button to begin sending.
    - The status label will update to show the sending progress (e.g., "Sending 1/50...").
    - A confirmation message will appear once all emails have been sent successfully.

## 🤝 Contributing

Contributions are welcome!
To contribute:

Fork the project

Create a feature branch (git checkout -b feature/your‑idea)

Commit your changes (git commit -m "Add feature")

Push to your branch (git push)

Open a Pull Request

## 📬 Contact

Maintained by rifatsh3ikh
