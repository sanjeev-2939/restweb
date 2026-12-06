Tamarind Table Django files

Templates:
  templates/restweb/base.html
  templates/restweb/index.html
  templates/restweb/menu.html
  templates/restweb/administration.html
  templates/restweb/contact.html

Static assets:
  static/css/style.css
  static/images/*.jpg

Copy the contents of templates/restweb into your app's templates/restweb folder. Copy the css and images folders into your app's static folder, preserving the subfolders. The templates use Django's {% load static %} and {% static %} tags.

The contact page uses sample Chennai contact details. Replace these with your actual details if needed.
