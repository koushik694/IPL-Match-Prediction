-- Run this after the app creates the schema (ddl-auto=update)
-- Seeds the 10 current IPL teams

INSERT IGNORE INTO teams (name, short_name, city, home_venue, logo_url) VALUES
('Mumbai Indians',               'MI',  'Mumbai',    'Wankhede Stadium, Mumbai',                     'https://upload.wikimedia.org/wikipedia/en/c/cd/Mumbai_Indians_Logo.svg'),
('Chennai Super Kings',          'CSK', 'Chennai',   'MA Chidambaram Stadium, Chennai',               'https://upload.wikimedia.org/wikipedia/en/2/2b/Chennai_Super_Kings_Logo.svg'),
('Royal Challengers Bangalore',  'RCB', 'Bangalore', 'M.Chinnaswamy Stadium, Bangalore',             'https://upload.wikimedia.org/wikipedia/en/2/2a/Royal_Challengers_Bangalore_2020.svg'),
('Kolkata Knight Riders',        'KKR', 'Kolkata',   'Eden Gardens, Kolkata',                        'https://upload.wikimedia.org/wikipedia/en/4/4c/Kolkata_Knight_Riders_Logo.svg'),
('Delhi Capitals',               'DC',  'Delhi',     'Arun Jaitley Stadium, Delhi',                  'https://upload.wikimedia.org/wikipedia/en/f/f5/Delhi_Capitals_Logo.svg'),
('Sunrisers Hyderabad',          'SRH', 'Hyderabad', 'Rajiv Gandhi Intl Cricket Stadium, Hyderabad', 'https://upload.wikimedia.org/wikipedia/en/8/81/Sunrisers_Hyderabad.svg'),
('Rajasthan Royals',             'RR',  'Jaipur',    'Sawai Mansingh Stadium, Jaipur',               'https://upload.wikimedia.org/wikipedia/en/6/60/Rajasthan_Royals_Logo.svg'),
('Punjab Kings',                 'PBKS','Chandigarh','IS Bindra Stadium, Chandigarh',                'https://upload.wikimedia.org/wikipedia/en/d/d4/Punjab_Kings_Logo.svg'),
('Lucknow Super Giants',         'LSG', 'Lucknow',   'Ekana Cricket Stadium, Lucknow',               'https://upload.wikimedia.org/wikipedia/en/thumb/b/b1/Lucknow_Super_Giants_IPL_Logo.svg/150px-Lucknow_Super_Giants_IPL_Logo.svg.png'),
('Gujarat Titans',               'GT',  'Ahmedabad', 'Narendra Modi Stadium, Ahmedabad',             'https://upload.wikimedia.org/wikipedia/en/0/09/Gujarat_Titans_Logo.svg');
