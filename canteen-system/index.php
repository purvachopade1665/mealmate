<!DOCTYPE html>
<html>
<head>
    <title>KKW Canteen</title>
    <style>
        body {
            background-color: #d0e8f2; /* pastel blue */
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 0;
            height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
        }

        /* Enhanced Logo Circle */
        .logo {
            position: relative;
            width: 160px;
            height: 160px;
            border-radius: 50%;
            background-color: #b8e0f2;
            border: 6px solid #4f9d92;
            box-shadow: 0 0 15px rgba(0, 0, 0, 0.1);
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 10px;
        }

        /* Roof */
        .roof {
            position: absolute;
            width: 0;
            height: 0;
            border-left: 30px solid transparent;
            border-right: 30px solid transparent;
            border-bottom: 30px solid #4f9d92;
            top: 35px;
            left: 50%;
            transform: translateX(-50%);
        }

        /* House base */
        .house {
            position: absolute;
            width: 60px;
            height: 50px;
            background-color: #4f9d92;
            top: 65px;
            left: 50%;
            transform: translateX(-50%);
            border-radius: 4px;
        }

        /* Door */
        .door {
            position: absolute;
            width: 15px;
            height: 25px;
            background-color: #ffffff;
            bottom: 8px;
            left: 50%;
            transform: translateX(-50%);
            border-radius: 2px;
        }

        /* Fork and Spoon */
        .fork, .spoon {
            position: absolute;
            font-size: 24px;
            color: #4f9d92;
            top: 50%;
            transform: translateY(-50%);
        }

        .fork {
            left: 10px;
        }

        .spoon {
            right: 10px;
        }

        /* Logo Text */
        .logo-text {
            font-size: 24px;
            font-weight: bold;
            color: #064663;
            margin-bottom: 25px;
            text-shadow: 1px 1px 2px #a1c4d0;
        }

        /* Main heading */
        h1 {
            color: #064663;
            margin: 10px 0;
        }

        /* Sub text */
        p {
            font-size: 1.2em;
            color: #064663;
            margin-bottom: 30px;
        }

        /* Buttons */
        .btn-container {
            display: flex;
            gap: 20px;
            flex-wrap: wrap;
            justify-content: center;
        }

        .btn {
            background-color: #75c9b7;
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 10px;
            font-size: 1em;
            cursor: pointer;
            transition: background-color 0.3s, transform 0.2s;
            text-decoration: none;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }

        .btn:hover {
            background-color: #4f9d92;
            transform: scale(1.05);
        }
    </style>
</head>
<body>

    <!-- Logo -->
    <div class="logo">
        <div class="roof"></div>
        <div class="house">
            <div class="door"></div>
        </div>
        <div class="fork">🍴</div>
        <div class="spoon">🥄</div>
    </div>
    <div class="logo-text">KKW CANTEEN</div>

    <!-- Heading and Paragraph -->
    <h1>Welcome to Our College Canteen</h1>
    <p>Quick, tasty and easy food ordering for students and staff</p>

    <!-- Buttons -->
    <div class="btn-container">
        <a href="login.php" class="btn">Login</a>
        <a href="register.php" class="btn">Register</a>
        <a href="menu.php" class="btn">Browse Menu</a>
    </div>

</body>
</html>









