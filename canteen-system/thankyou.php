<!DOCTYPE html>
<html>
<head>
    <title>Thank You</title>
    <style>
        body {
            margin: 0;
            padding: 0;
            background: linear-gradient(135deg, #dff6ff, #b3e0ff);
            font-family: 'Segoe UI', sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            text-align: center;
        }

        .thankyou-box {
            background-color: #ffffffdd;
            padding: 40px 30px;
            border-radius: 20px;
            box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
            animation: fadeIn 1.2s ease-in-out;
        }

        h1 {
            font-size: 36px;
            color: #0077b6;
            margin-bottom: 20px;
        }

        p {
            font-size: 20px;
            color: #333;
            margin-top: 10px;
        }

        .emoji {
            font-size: 48px;
            margin-bottom: 15px;
        }

        .home-btn {
            display: inline-block;
            margin-top: 25px;
            padding: 12px 24px;
            background-color: #0077b6;
            color: white;
            border: none;
            border-radius: 8px;
            text-decoration: none;
            font-size: 16px;
        }

        .home-btn:hover {
            background-color: #005f8f;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
    </style>
</head>
<body>

    <div class="thankyou-box">
        <div class="emoji">✨</div>
        <h1>Thank You for Your Order!</h1>
        <p>Your food will be served shortly.</p>
        <p>We appreciate your visit!</p>
        <a href="menu.php" class="home-btn">Back to Menu</a>
    </div>

</body>
</html>