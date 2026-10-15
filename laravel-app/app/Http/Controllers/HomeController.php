<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class HomeController extends Controller
{
    /**
     * Landing Page
     */
    public function index()
    {
        return view('home');
    }

    /**
     * Get To Know Page
     */
    public function getToKnow()
    {
        return view('getknow');
    }
}