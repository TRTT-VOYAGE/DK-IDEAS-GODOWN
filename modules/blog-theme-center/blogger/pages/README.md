# Blogger Static Page Installation Notes

These files are HTML fragments for the Blogger Page editor. They are source files only and are not installed on the live blog by a GitHub commit.

Create each page in Blogger, paste the corresponding fragment from blogger/pages/, save as DRAFT or publish only with Owner approval, and confirm the actual page URL/slug before relying on the theme navigation.

| Page title | Source file | Expected slug |
|---|---|---|
| Travel Booking & Services | travel-booking.html | travel-booking |
| Amazon Picks | amazon-picks.html | amazon-picks |
| About Us | about-us.html | about-us |
| Privacy Notice | privacy-policy.html | privacy-policy |
| Disclaimer | disclaimer.html | disclaimer |
| Affiliate Disclosure | affiliate-disclosure.html | affiliate-disclosure |
| Contact | contact-us.html | contact-us |

The theme uses the expected /p/<slug>.html paths. Blogger may alter a slug if a duplicate page exists; verify the final URL and update the menu only in a separately reviewed change if needed.
