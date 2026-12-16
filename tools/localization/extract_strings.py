#!/usr/bin/env python3
"""
FILMKIT SEO Phase 02.A.2 Expanded Master String Extraction Script
Contains complete, verified English master content including 4 FAQ categories, marketing copy & support page strings.
"""

import json
import os
import sys

SOURCE_DICTIONARY = {
    "brand": {
        "title": "FILMKIT",
        "subtitle": "Analog Camera"
    },
    "hero": {
        "headlineFirst": "Build your camera.",
        "headlineSecond": "Find your film.",
        "description": "Combine 24 cameras, 64 lenses, 100 films and 40 filters to create a look that's entirely your own.",
        "purchaseMessage": "One-time purchase. No subscription.",
        "downloadAction": "Get it on Google Play ↗"
    },
    "editorial": {
        "sec1Title": "Your entire analog world.",
        "sec1Body": "FILMKIT brings the spirit of analog photography into your pocket. A modular film camera, a collection of vintage-inspired optics, a library of film simulations, and a personal darkroom — all in one Android app. Build your own camera, discover your favorite combinations, and experience a photographic look that is entirely your own.",
        "sec2Title": "Build your camera before you shoot.",
        "sec2Body": "Every camera, lens, film, and filter combination has its own character. Explore the collection, build your camera, and see your creative choices come to life in the viewfinder.",
        "camTitle": "24 Cameras",
        "camBody": "Explore classic 35mm rangefinders, mechanical SLRs, medium format, instant, panoramic, compact, and experimental camera designs.",
        "lensTitle": "64 Lenses",
        "lensBody": "Discover classic primes, wide-angle lenses, telephoto lenses, dreamy soft focus, swirly bokeh, fisheye distortion, toy optics, and pinhole photography.",
        "filmTitle": "100 Films",
        "filmBody": "Explore film simulations with natural colors, cinematic tones, nostalgic palettes, expressive colors, and classic black-and-white photography.",
        "filterTitle": "40 Filters",
        "filterBody": "Experiment with mist, diffusion, star effects, color filters, and other creative optical effects to soften highlights and transform light.",
        "workflowTitle": "Shoot. Develop. Collect.",
        "shootTitle": "Shoot",
        "shootBody": "Build your camera, choose your lens, find your film, and experience your creative choices live in the viewfinder.",
        "devTitle": "Develop",
        "devBody": "Rediscover your photographs in your personal digital darkroom with non-destructive editing, double exposures, and custom LUTs.",
        "collectTitle": "Collect",
        "collectBody": "Organize your photography into virtual film rolls, create contact sheets, and save your favorite photographic recipes.",
        "purchTitle": "One purchase. Yours forever.",
        "purchBody": "All 24 cameras. All 64 lenses. All 100 films. All 40 filters. The entire collection, included in one purchase. No ads. No subscriptions. No in-app purchases. Just you, your camera, and endless creative possibilities.",
        "tagline": "A little more film. A little more feeling.",
        "viewMore": "View more ↗",
        "moreThanFilter": "More than a filter.",
        "moreThanFilterBody": "Photography is about more than color. Build your camera, explore optical character, discover different film stocks, and create photographs that feel uniquely yours.",
        "yourRules": "Your camera. Your rules.",
        "yourRulesBody": "There is no single way to photograph the world. Combine different cameras, lenses, films, and filters to discover your own photographic language.",
        "seeBeforeShoot": "See it before you shoot.",
        "seeBeforeShootBody": "Experience your creative choices live in the viewfinder. Find the right feeling before capturing the moment.",
        "darkroomPocket": "The darkroom in your pocket.",
        "darkroomPocketBody": "The creative process doesn't end when you press the shutter. Rediscover your photographs, experiment with different looks, and refine every detail in your personal digital darkroom.",
        "buyOnce": "Buy once. Create endlessly."
    },
    "faq": {
        "title": "Frequently asked questions.",
        "catAbout": "About FILMKIT",
        "qAbout1": "What is FILMKIT?",
        "aAbout1": "FILMKIT is a modular film camera and creative photography app for Android. It brings together camera bodies, vintage-inspired lenses, film simulations, optical filters, and a personal digital darkroom in one photographic experience.",
        "qAbout2": "How is FILMKIT different from other film camera apps?",
        "aAbout2": "FILMKIT is more than a collection of film filters. Instead of simply applying a preset, you can build your own camera by combining different camera bodies, compatible lenses, film stocks, and optical filters. Every combination offers its own photographic character.",
        "qAbout3": "Is FILMKIT suitable for beginners?",
        "aAbout3": "Absolutely. You don't need to understand traditional film photography to get started. Simply choose a camera, find a film you love, and start shooting. Explore more creative possibilities at your own pace.",
        "qAbout4": "Do I need a professional camera phone?",
        "aAbout4": "No. FILMKIT uses the camera on your compatible Android device. You can explore analog-inspired photography without purchasing additional camera equipment. Available capabilities may vary depending on your device.",
        "qAbout5": "Does FILMKIT support video recording?",
        "aAbout5": "Yes. FILMKIT brings supported film simulations and creative optical effects to video, allowing you to capture moving images with your own analog-inspired character.",
        "qAbout6": "Is FILMKIT available for iOS?",
        "aAbout6": "FILMKIT is currently available for Android through Google Play.",

        "catCreative": "Creative Experience",
        "qCreative1": "How does the modular camera system work?",
        "aCreative1": "Choose from 24 camera bodies, 64 lenses, 100 film stocks, and 40 optical filters. Combine compatible equipment to build a camera that reflects your personal photographic style.",
        "qCreative2": "What makes the 100 film stocks different?",
        "aCreative2": "Each film stock offers its own interpretation of color, contrast, tonal response, and photographic character. Explore natural colors, nostalgic tones, cinematic palettes, expressive colors, and timeless black-and-white photography.",
        "qCreative3": "Can I preview film effects before shooting?",
        "aCreative3": "Yes. Your creative choices appear live in the viewfinder, allowing you to explore supported film simulations and optical effects before pressing the shutter.",
        "qCreative4": "Does FILMKIT recreate analog film imperfections?",
        "aCreative4": "Yes. Explore film grain, halation, light leaks, film burns, dust, and scratches. These analog-inspired imperfections bring texture, atmosphere, and individuality to your photographs.",
        "qCreative5": "Can I save my own photographic recipes?",
        "aCreative5": "Yes. Save your favorite photographic configurations as Recipes and return to them whenever inspiration strikes. Build a personal collection of looks that feels entirely your own.",
        "qCreative6": "Can I use my own LUTs?",
        "aCreative6": "Yes. FILMKIT supports custom LUTs, allowing you to expand your creative collection beyond the included film stocks and develop your own color signatures.",

        "catDarkroom": "Darkroom & Photography",
        "qDarkroom1": "What is Darkroom?",
        "aDarkroom1": "Darkroom is your personal digital photography workspace. Rediscover your photographs, refine colors and tones, explore film simulations, and experiment with creative effects after capturing an image.",
        "qDarkroom2": "Can I change film after taking a photo?",
        "aDarkroom2": "Yes. For supported photographs, Darkroom allows you to revisit your creative decisions and explore different film stocks and photographic looks after shooting.",
        "qDarkroom3": "Can I edit existing photos from my gallery?",
        "aDarkroom3": "Yes. Import existing photographs into Darkroom and explore FILMKIT's creative tools without having to capture a new image.",
        "qDarkroom4": "Does editing preserve the original photo?",
        "aDarkroom4": "FILMKIT's non-destructive editing workflow allows you to experiment with supported photographs without permanently replacing the original image.",
        "qDarkroom5": "What are Film Rolls?",
        "aDarkroom5": "Film Rolls are virtual photographic collections inspired by traditional rolls of film. Organize your photographs into meaningful collections, document different experiences, and revisit your photographic journeys.",
        "qDarkroom6": "What is a Contact Sheet?",
        "aDarkroom6": "A Contact Sheet brings multiple photographs from a film roll together into a single visual composition. Inspired by traditional darkroom practices, it offers a beautiful way to review, collect, and present your photographs.",
        "qDarkroom7": "Are exported photos watermarked?",
        "aDarkroom7": "No. FILMKIT does not add a mandatory branding watermark to your exported photographs. Your photographs remain yours.",
        "qDarkroom8": "Is there a limit to how many photos I can take?",
        "aDarkroom8": "FILMKIT does not impose a purchase-based limit on the total number of photographs you can capture. Keep shooting and creating new film rolls, subject to your device's available storage.",

        "catPurchase": "Purchase, Ownership & Privacy",
        "qPurchase1": "What is included when I purchase FILMKIT?",
        "aPurchase1": "The entire included collection: 24 camera bodies, 64 lenses, 100 film stocks, 40 optical filters, analog imperfections, Darkroom, Film Rolls, Recipes, and supported creative photography tools. Everything included in the current paid edition is available through one purchase.",
        "qPurchase2": "Does FILMKIT require a subscription?",
        "aPurchase2": "No. FILMKIT is a paid application with a one-time purchase. There are no recurring subscription fees.",
        "qPurchase3": "Are there ads or in-app purchases?",
        "aPurchase3": "No. FILMKIT is designed to provide an uninterrupted photographic experience without advertising, subscriptions, or additional in-app purchases in its paid edition.",
        "qPurchase4": "Can I reinstall FILMKIT after changing phones?",
        "aPurchase4": "Yes. You can generally reinstall FILMKIT on a compatible Android device using the Google Play account that originally purchased the application, subject to Google Play's purchase and availability policies.",
        "qPurchase5": "Can I use FILMKIT on multiple devices?",
        "aPurchase5": "You can generally install your purchased application on multiple compatible Android devices associated with the same purchasing Google Play account, subject to Google Play's policies.",
        "qPurchase6": "Do I need to create an account?",
        "aPurchase6": "No separate FILMKIT account is required. Simply install the application and start exploring your photographic possibilities.",
        "qPurchase7": "Does FILMKIT work offline?",
        "aPurchase7": "FILMKIT's core photography and editing tools are designed to work locally on your device. An internet connection may be required for downloading, updating, purchase verification, or other online services.",
        "qPurchase8": "Are my photos uploaded to a server?",
        "aPurchase8": "FILMKIT is designed around local image processing. Your photographs are processed on your device rather than requiring cloud-based photo processing. Please refer to our Privacy Policy for complete information about data handling.",
        "qPurchase9": "Does FILMKIT use AI to process photos?",
        "aPurchase9": "FILMKIT's photographic experience is built around film simulations, optical effects, and image-processing techniques rather than relying on cloud-based generative AI to create your photographs.",
        "qPurchase10": "Will future updates require additional payments?",
        "aPurchase10": "FILMKIT is currently offered as a one-time purchase without subscriptions or in-app purchases. Updates to the purchased application are distributed through Google Play. Any future changes to the product or its pricing will be communicated transparently.",

        "supportCTA": "Still have questions?",
        "supportSub": "We're here to help. Visit our Support page for assistance with purchases, compatibility, technical issues, and your FILMKIT experience.",
        "contactSupport": "Contact Support ↗"
    },
    "supportPage": {
        "title": "FILMKIT Support",
        "intro": "Need help with FILMKIT? We're here to help with technical issues, purchases, refunds, and any questions about the app.",
        "contactTitle": "Contact us",
        "contactHelp": "For technical issues, questions, or feedback, please contact us directly. When reporting a problem, including the following information will help us understand and resolve it more quickly:",
        "itemDevice": "Device manufacturer and model",
        "itemAndroid": "Android version",
        "itemVersion": "FILMKIT version",
        "itemDesc": "Description of the issue",
        "itemSteps": "Steps to reproduce the issue",
        "itemScreenshots": "Screenshots or screen recordings, if available",
        "gpaNote": "For purchase or refund inquiries, please include your Google Play order number, which begins with GPA.",
        "respTitle": "Response times",
        "respBody": "We aim to respond to support requests within 3 business days.<br/>Purchase and refund inquiries are prioritized, with a target response time of 24 hours.",
        "purchasesTitle": "Purchases",
        "purchasesBody": "FILMKIT is a one-time paid application available through Google Play. Your purchase includes access to all features and collections included in the app.",
        "noSub": "No subscriptions.",
        "noIap": "No in-app purchases.",
        "noFees": "No recurring fees.",
        "paymentsNote": "All payments are processed through Google Play. There is no subscription to manage or cancel.",
        "reinstallTitle": "Reinstalling FILMKIT",
        "reinstallBody": "If you have already purchased FILMKIT, you can reinstall it on a compatible Android device using the same Google account, subject to Google Play availability.<br/>You do not need to purchase the app again.<br/>If Google Play asks you to pay again, please check that you are signed in with the Google account used for your original purchase.",
        "refundsTitle": "Refunds",
        "refundsBody": "Refund requests are handled in accordance with Google Play policies and applicable consumer protection laws.",
        "within48Title": "Within 48 hours of purchase",
        "within48Body": "You may request a refund directly through Google Play. Eligibility depends on the circumstances of your purchase and Google's refund policies.",
        "refundLink": "Request a Google Play refund ↗",
        "after48Title": "After 48 hours",
        "after48Body": "Please contact us directly at filmkitsapp@gmail.com with your Google Play order number (GPA) and a description of the issue.<br/>We review refund requests individually, particularly in cases involving accidental charges, device incompatibility, or technical problems that prevent the app from functioning as intended.",
        "filmExpTitle": "Understanding the film experience",
        "filmExpBody": "FILMKIT is designed to recreate the character and imperfections of analog photography. Different combinations of camera bodies, lenses, film stocks, and optical filters produce different visual results.",
        "compatTitle": "Device compatibility",
        "compatBody": "FILMKIT uses your device's camera hardware and image processing capabilities. Available camera features, image quality, and processing performance may vary depending on your device, Android version, and hardware capabilities.<br/>If you experience crashes, camera freezes, capture failures, or problems saving photos, please let us know so we can investigate.",
        "feedbackTitle": "Feedback & suggestions",
        "feedbackBody": "FILMKIT is built for people who enjoy the character, creativity, and experience of film photography.<br/>We welcome your feedback, feature suggestions, and ideas for new cameras, lenses, films, and creative tools. Your feedback helps shape the future of FILMKIT.",
        "devTitle": "Developer",
        "madeInVn": "Made in Vietnam with love."
    },
    "footer": {
        "privacy": "Privacy Policy",
        "support": "Support",
        "copyright": "© 2026 S²olstice. All rights reserved.",
        "language": "Language:",
        "dark": "Dark Mode",
        "light": "Light Mode"
    },
    "viewer": {
        "close": "Close",
        "previous": "Previous photograph",
        "next": "Next photograph",
        "zoomIn": "Zoom in",
        "zoomOut": "Zoom out"
    }
}

def main():
    os.makedirs("tools/localization/translations", exist_ok=True)
    out_path = "tools/localization/translations/en-US.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(SOURCE_DICTIONARY, f, indent=2, ensure_ascii=False)
    print(f"[EXTRACT] Master English strings extracted successfully to {out_path}")

if __name__ == "__main__":
    main()
