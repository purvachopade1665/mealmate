<!DOCTYPE html>
<html>
<head>
    <title>Welcome to Canteen 🍴</title>
    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #d0f0ff, #f3fcff);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
        }

        .container {
            text-align: center;
            background: white;
            padding: 50px;
            border-radius: 20px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        }

        h1 {
            font-size: 36px;
            color: #0077b6;
        }

        p {
            color: #555;
            margin-bottom: 30px;
        }

        .btn {
            display: inline-block;
            margin: 10px;
            padding: 12px 30px;
            font-size: 16px;
            color: white;
            background: #00b4d8;
            border: none;
            border-radius: 30px;
            text-decoration: none;
            transition: background 0.3s ease;
        }

        .btn:hover {
            background: #0096c7;
        }
    </style>
</head>
<body>

    <div class="container">
        <h1>🍽 Welcome to Our College Canteen</h1>
        <p>Quick, tasty and easy food ordering for students & staff</p>

        <a href="login.php" class="btn">Login</a>
        <a href="register.php" class="btn">Register</a>
        <a href="menu.php" class="btn">Browse Menu</a>
    </div>

</body>
</html>

