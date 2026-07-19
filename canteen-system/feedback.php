<?php
session_start();
$conn = new mysqli("localhost", "root", "", "canteen_db");

if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $user_id = $_SESSION['user_id'];
    $feedback = $conn->real_escape_string($_POST['feedback']);

    $conn->query("INSERT INTO feedback (user_id, feedback) VALUES ('$user_id', '$feedback')");
    header("Location: thanks.php");
    exit;
}
?>

<!DOCTYPE html>
<html>
<head>
    <title>Feedback</title>
    <style>
        body {
            margin: 0;
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #d0f0ff, #f3fcff);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }

        .feedback-box {
            background: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
            text-align: center;
            max-width: 500px;
        }

        h2 {
            color: #0077b6;
            margin-bottom: 20px;
        }

        textarea {
            width: 100%;
            height: 100px;
            padding: 10px;
            border: 1px solid #ccc;
            border-radius: 10px;
            font-size: 16px;
            resize: none;
        }

        button {
            margin-top: 20px;
            padding: 10px 20px;
            background-color: #00b4d8;
            color: white;
            border: none;
            border-radius: 25px;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background-color: #0077b6;
        }
    </style>
</head>
<body>
    <div class="feedback-box">
        <h2>We value your feedback 📝</h2>
        <form method="POST">
            <textarea name="feedback" placeholder="Write your feedback here..." required></textarea><br>
            <button type="submit">Submit Feedback</button>
        </form>
    </div>
</body>
</html>
