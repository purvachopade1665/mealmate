<!DOCTYPE html>
<html>
<head>
    <title>Login - Canteen</title>
    <style>
        body {
            background: linear-gradient(135deg, #d0f0ff, #f3fcff);
            font-family: 'Segoe UI', sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .login-box {
            background: white;
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.1);
            width: 320px;
            text-align: center;
        }

        h2 {
            color: #0077b6;
        }

        input[type="email"],
        input[type="password"],
        input[type="submit"] {
            width: 100%;
            padding: 12px;
            margin: 10px 0;
            border: none;
            border-radius: 10px;
            font-size: 15px;
        }

        input[type="submit"] {
            background: #00b4d8;
            color: white;
            cursor: pointer;
        }

        input[type="submit"]:hover {
            background: #0096c7;
        }

        .footer {
            text-align: center;
            margin-top: 30px;
            font-size: 13px;
            color: #777;
        }
    </style>
</head>
<body>

    <div class="login-box">
        <h2>Login to Canteen</h2>
        <form action="login-process.php" method="POST">
            <input type="email" name="email" placeholder="Email" required>
            <input type="password" name="password" placeholder="Password" required>
            <input type="submit" value="Login">
        </form>
    </div>

</body>
</html>

