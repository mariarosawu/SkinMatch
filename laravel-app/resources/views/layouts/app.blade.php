<!DOCTYPE html>
<html lang="en" translate="yes">
<head>

    <meta charset="UTF-8">

    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>@yield('title', 'SkinMatch')</title>

    <!-- Google Font -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

    <!-- Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css">

    <!-- Bootstrap -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

    <!-- Global CSS -->
    <link rel="stylesheet" href="{{ asset('css/style.css') }}">

    <!-- Page Specific CSS -->
    @stack('styles')

</head>

<body>

    <!-- Navbar -->
    <header id="site-header">

        <nav class="navbar">

            <a href="/" class="logo">
                SkinMatch
            </a>

            <!-- Hamburger (mobile) -->
            <button class="nav-toggle" id="navToggle" aria-label="Toggle navigation">
                <span></span>
                <span></span>
                <span></span>
            </button>

            <ul id="navMenu">

                <li>
                    <a href="/">Home</a>
                </li>

                <li>
                    <a href="/get-to-know">Get To Know</a>
                </li>

                <li>
                    <a href="/recommendation">Recommendation</a>
                </li>

                <li>
                    <a href="/about">About</a>
                </li>

            </ul>

        </nav>

    </header>


    <!-- Main Content -->
    <main>

        @yield('content')

    </main>


    <footer class="site-footer">
        <p class="footer-brand">SkinMatch</p>
        <p class="footer-tagline">Find What Your Skin Truly Needs</p>
        <p class="footer-copyright">
            © 2026 SkinMatch · Maria Ayu · All Rights Reserved
        </p>
    </footer>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

    <!-- App JS -->
    <script src="{{ asset('js/app.js') }}"></script>

    <!-- Page Specific Scripts -->
    @stack('scripts')

</body>
</html>