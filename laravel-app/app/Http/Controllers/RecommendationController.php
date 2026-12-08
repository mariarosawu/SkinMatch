<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Log;
use Illuminate\Http\Client\ConnectionException;

class RecommendationController extends Controller
{
    /**
     * Display the home page.
     */
    public function home()
    {
        return view('home');
    }

    /**
     * Display the recommendation page.
     */
    public function index()
    {
        $skinTypes = [
            (object)[
                'name' => 'normal',
                'description' => 'Balanced oil and moisture.',
                'image' => 'images/skin-type/normal.png'
            ],
            (object)[
                'name' => 'dry',
                'description' => 'Lacks moisture and feels tight.',
                'image' => 'images/skin-type/dry.jpg'
            ],
            (object)[
                'name' => 'oily',
                'description' => 'Produces excess sebum.',
                'image' => 'images/skin-type/oily.png'
            ],
            (object)[
                'name' => 'combination',
                'description' => 'Oily T-zone with dry cheeks.',
                'image' => 'images/skin-type/combi.png'
            ],
            (object)[
                'name' => 'sensitive',
                'description' => 'Easily irritated or reactive.',
                'image' => 'images/skin-type/sensitive.jpg'
            ],
            (object)[
                'name' => 'acne-prone',
                'description' => 'Prone to acne and clogged pores.',
                'image' => 'images/skin-type/acne-prone.png'
            ],
        ];

        $skinConcerns = [
            (object)['name'=>'acne', 'description'=>'Breakouts and pimples', 'image'=>'images/skin-concern/1acne.png'],
            (object)['name'=>'clogged pores', 'description'=>'Pores blocked by oil and dead skin cells', 'image'=>'images/skin-concern/2clogged_pores.jpg'],
            (object)['name'=>'blackheads', 'description'=>'Open clogged pores with dark surfaces', 'image'=>'images/skin-concern/3blackheads.png'],
            (object)['name'=>'whiteheads', 'description'=>'Closed clogged pores with small white bumps', 'image'=>'images/skin-concern/4whiteheads.png'],
            (object)['name'=>'excess oil', 'description'=>'Excessive oil production and shiny skin', 'image'=>'images/skin-concern/5excessoil.png'],
            (object)['name'=>'irritation skin', 'description'=>'Skin that is easily irritated', 'image'=>'images/skin-concern/6irritation.jpg'],
            (object)['name'=>'dehydrated skin', 'description'=>'Skin lacking water and hydration', 'image'=>'images/skin-concern/7dehydrated.jpg'],
            (object)['name'=>'sensitive skin', 'description'=>'Skin that reacts easily to products or environmental factors', 'image'=>'images/skin-concern/8sensitive.jpg'],
            (object)['name'=>'damaged skin barrier', 'description'=>'A weakened skin barrier that struggles to retain moisture', 'image'=>'images/skin-concern/9damaged_skin_barrier.png'],
            (object)['name'=>'mild acne', 'description'=>'Mild breakouts with occasional pimples', 'image'=>'images/skin-concern/10mild_acne.png'],
            (object)['name'=>'dull skin', 'description'=>'Skin that lacks brightness and radiance', 'image'=>'images/skin-concern/11dull_skin.jpg'],
            (object)['name'=>'redness', 'description'=>'Red or uncomfortable skin', 'image'=>'images/skin-concern/12redness.png'],
            (object)['name'=>'uneven skin tone', 'description'=>'Skin tone that appears inconsistent', 'image'=>'images/skin-concern/13uneven.jpg'],
            (object)['name'=>'hyperpigmentation', 'description'=>'Darkened areas caused by excess melanin', 'image'=>'images/skin-concern/14hyperpigmentation.png'],
            (object)['name'=>'acne marks', 'description'=>'Marks left behind after acne heals', 'image'=>'images/skin-concern/15acne_marks.jpg'],
            (object)['name'=>'inflammed acne', 'description'=>'Red, swollen, or painful acne', 'image'=>'images/skin-concern/16inflammed_acne.png'],
            (object)['name'=>'early aging', 'description'=>'Early visible signs of skin aging', 'image'=>'images/skin-concern/17early_aging.png'],
            (object)['name'=>'fine lines', 'description'=>'Small lines that appear on the skin', 'image'=>'images/skin-concern/18_fine_lines.jpg'],
            (object)['name'=>'dark spots', 'description'=>'Visible dark spots or patches on the skin', 'image'=>'images/skin-concern/19dark_spots.png'],
            (object)['name'=>'uv exposure', 'description'=>'Skin concerns related to ultraviolet radiation exposure', 'image'=>'images/skin-concern/20_uv.jpg'],
        ];

        return view('recommendation', compact(
            'skinTypes',
            'skinConcerns'
        ));
    }

    /**
     * Process the recommendation request through FastAPI.
     */
    public function recommend(Request $request)
    {
        $validated = $request->validate([
            'skin_type'            => 'required|string',
            'skin_concern'         => 'required|array|min:1',
            'skin_concern.*'       => 'string',
            'active_ingredients'   => 'nullable|array',
            'active_ingredients.*' => 'string',
        ]);

        try {
            $response = Http::timeout(15)->post('http://127.0.0.1:8001/recommend', [
                'skin_type'          => strtolower(trim($validated['skin_type'])),
                'skin_concern'       => $validated['skin_concern'],
                'active_ingredients' => $validated['active_ingredients'] ?? [],
            ]);
        } catch (ConnectionException $e) {
            Log::error('SkinMatch AI connection failed.', ['message' => $e->getMessage()]);

            return back()->withInput()->withErrors(['api' => 'The recommendation service is unavailable. Please try again later.']);
        } catch (\Exception $e) {
            Log::error('SkinMatch recommendation error.', ['message' => $e->getMessage()]);

            return back()->withInput()->withErrors(['api' => 'Something went wrong while processing your recommendation.']);
        }

        if (! $response->successful()) {
            Log::error('SkinMatch AI request failed.', [
                'status'   => $response->status(),
                'response' => $response->body(),
            ]);

            return back()->withInput()->withErrors(['api' => 'Your recommendation could not be processed.']);
        }

        $data = $response->json() ?? [];
        $summary = $data['_summary'] ?? [];
        unset($data['_summary']);

        if (empty($data['facewash']) && empty($data['moisturizer']) && empty($data['sunscreen'])) {
            return back()->withInput()->withErrors(['api' => 'No matching products were found.']);
        }

        return view('result', [
            'data'    => $data,
            'summary' => $summary,
            'input'   => $validated,
        ]);
    }

    /**
     * Display the Get To Know page.
     */
    public function getToKnow()
    {
        return view('getknow');
    }

    /**
     * Display the About page.
     */
    public function about()
    {
        return view('about');
    }
}