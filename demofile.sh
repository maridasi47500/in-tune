
mkdir templates 
python3 scaffold.py user username email password phone country_id:references
python3 scaffold.py country name language_id:references
python3 scaffold.py language name short_name
python3 scaffold.py carte_visuelle pic:file user_id:references description timestamp language_id:references lat lon place_name
python3 scaffold.py post language_id:references content user_id:references  lat lon place_name
python3 scaffold.py translation_for_visitor carte_id:references country_id:references language_id:references
