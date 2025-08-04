#!/usr/bin/env python3
"""
CareerCarve Mobile App - Complete Self-Contained Application
This file includes dependency installation and the complete Flask app
"""

import subprocess
import sys
import os

def install_dependencies():
    """Install required dependencies if not already installed"""
    print("🔧 Checking and installing dependencies...")
    
    required_packages = ['flask']
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is already installed")
        except ImportError:
            print(f"📦 Installing {package}...")
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", package])
                print(f"✅ {package} installed successfully")
            except subprocess.CalledProcessError:
                print(f"❌ Failed to install {package}")
                return False
    
    print("✅ All dependencies are ready!")
    return True

# Install dependencies first
if not install_dependencies():
    print("❌ Failed to install dependencies. Please install Flask manually:")
    print("pip install flask")
    sys.exit(1)

# Now import Flask after ensuring it's installed
from flask import Flask, render_template_string

# Create Flask app
app = Flask(__name__)

# HTML Template for the CareerCarve Home Screen
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CareerCarve - Your Career Journey</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #f5f5f5;
            color: #333;
            line-height: 1.6;
        }
        
        .container {
            max-width: 414px; /* iPhone 12 Pro Max width */
            margin: 0 auto;
            background: white;
            min-height: 100vh;
            position: relative;
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 30px 20px;
            text-align: center;
            color: white;
            border-radius: 0 0 20px 20px;
        }
        
        .header h1 {
            font-size: 28px;
            margin-bottom: 10px;
        }
        
        .header h3 {
            font-size: 18px;
            font-weight: 300;
            opacity: 0.9;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            padding: 20px;
        }
        
        .stat-card {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            border-left: 4px solid;
        }
        
        .stat-card.goals {
            border-left-color: #28a745;
        }
        
        .stat-card.skills {
            border-left-color: #007bff;
        }
        
        .stat-card h3 {
            font-size: 24px;
            margin-bottom: 5px;
        }
        
        .stat-card h4 {
            font-size: 14px;
            color: #666;
            margin-bottom: 10px;
        }
        
        .stat-card .number {
            font-size: 24px;
            font-weight: bold;
        }
        
        .goals .number { color: #28a745; }
        .skills .number { color: #007bff; }
        
        .section {
            background: white;
            margin: 15px 20px;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        
        .section h3 {
            margin-bottom: 15px;
            font-size: 18px;
        }
        
        .actions-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
        }
        
        .action-card {
            padding: 15px;
            border-radius: 10px;
            color: white;
            text-align: center;
            font-weight: bold;
            text-decoration: none;
            display: block;
            transition: transform 0.2s;
        }
        
        .action-card:hover {
            transform: translateY(-2px);
        }
        
        .action-card.jobs {
            background: linear-gradient(45deg, #ff6b6b, #ee5a24);
        }
        
        .action-card.skills {
            background: linear-gradient(45deg, #4ecdc4, #44a08d);
        }
        
        .action-card.resume {
            background: linear-gradient(45deg, #45b7d1, #96c93d);
        }
        
        .action-card.goals {
            background: linear-gradient(45deg, #f093fb, #f5576c);
        }
        
        .recommendation {
            padding: 15px;
            border-radius: 10px;
            margin: 10px 0;
            border: 1px solid;
        }
        
        .recommendation.goal {
            background: #fff3cd;
            border-color: #ffeaa7;
        }
        
        .recommendation.job {
            background: #d1ecf1;
            border-color: #bee5eb;
        }
        
        .recommendation.learning {
            background: #d4edda;
            border-color: #c3e6cb;
        }
        
        .career-paths {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
        }
        
        .career-card {
            padding: 20px;
            border-radius: 12px;
            color: white;
            text-align: center;
            text-decoration: none;
            display: block;
        }
        
        .career-card.design {
            background: linear-gradient(135deg, #667eea, #764ba2);
        }
        
        .career-card.tech {
            background: linear-gradient(135deg, #f093fb, #f5576c);
        }
        
        .career-card.business {
            background: linear-gradient(135deg, #4facfe, #00f2fe);
        }
        
        .career-card.marketing {
            background: linear-gradient(135deg, #43e97b, #38f9d7);
        }
        
        .career-card h4 {
            margin-bottom: 5px;
        }
        
        .skills-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }
        
        .skill-tag {
            background: #e3f2fd;
            color: #1976d2;
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 14px;
        }
        
        .skill-tag.purple {
            background: #f3e5f5;
            color: #7b1fa2;
        }
        
        .skill-tag.green {
            background: #e8f5e8;
            color: #388e3c;
        }
        
        .skill-tag.orange {
            background: #fff3e0;
            color: #f57c00;
        }
        
        .skill-tag.pink {
            background: #fce4ec;
            color: #c2185b;
        }
        
        .skill-tag.teal {
            background: #e0f2f1;
            color: #00695c;
        }
        
        .bottom-nav {
            position: fixed;
            bottom: 0;
            left: 50%;
            transform: translateX(-50%);
            background: white;
            border-top: 1px solid #e0e0e0;
            padding: 15px;
            display: flex;
            justify-content: space-around;
            width: 100%;
            max-width: 414px;
        }
        
        .nav-item {
            text-align: center;
            color: #666;
            text-decoration: none;
        }
        
        .nav-item.active {
            color: #667eea;
            font-weight: bold;
        }
        
        .content {
            padding-bottom: 80px; /* Space for bottom nav */
        }
        
        @media (max-width: 414px) {
            .container {
                max-width: 100%;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="content">
            <!-- Header Section -->
            <div class="header">
                <h1>👋 Welcome Back, Sarah!</h1>
                <h3>Your Career Dashboard</h3>
                <p style="opacity: 0.8; margin-top: 10px;">Track your progress • Discover opportunities • Shape your future</p>
            </div>
            
            <!-- Quick Stats -->
            <div class="stats-grid">
                <div class="stat-card goals">
                    <h3>🎯</h3>
                    <h4>Goals Completed</h4>
                    <div class="number">12/15</div>
                </div>
                <div class="stat-card skills">
                    <h3>📈</h3>
                    <h4>Skills Level</h4>
                    <div class="number">85%</div>
                </div>
            </div>
            
            <!-- Quick Actions -->
            <div class="section">
                <h3>🚀 Quick Actions</h3>
                <div class="actions-grid">
                    <a href="#coming-soon" class="action-card jobs">🔍 Find Jobs</a>
                    <a href="#coming-soon" class="action-card skills">📚 Skill Builder</a>
                    <a href="#coming-soon" class="action-card resume">💼 Resume Builder</a>
                    <a href="#coming-soon" class="action-card goals">🎯 Career Goals</a>
                </div>
            </div>
            
            <!-- Today's Recommendations -->
            <div class="section">
                <h3>💡 Personalized for You</h3>
                <div class="recommendation goal">
                    <strong>🎯 Goal Reminder:</strong> Complete your UX Design certification by Friday
                </div>
                <div class="recommendation job">
                    <strong>💼 Job Match:</strong> Senior Product Designer at TechCorp (95% match)
                </div>
                <div class="recommendation learning">
                    <strong>📚 Learning:</strong> New course: "Advanced UI/UX Principles" available
                </div>
            </div>
            
            <!-- Career Paths -->
            <div class="section">
                <h3>🛤️ Explore Career Paths</h3>
                <div class="career-paths">
                    <a href="#coming-soon" class="career-card design">
                        <h4>🎨 UI/UX Designer</h4>
                        <p>Create amazing user experiences</p>
                    </a>
                    <a href="#coming-soon" class="career-card tech">
                        <h4>💻 Software Developer</h4>
                        <p>Build the future with code</p>
                    </a>
                    <a href="#coming-soon" class="career-card business">
                        <h4>📊 Product Manager</h4>
                        <p>Lead product strategy</p>
                    </a>
                    <a href="#coming-soon" class="career-card marketing">
                        <h4>🎯 Digital Marketing</h4>
                        <p>Grow brands online</p>
                    </a>
                </div>
            </div>
            
            <!-- Trending Skills -->
            <div class="section">
                <h3>🚀 Hot Skills in Demand</h3>
                <div class="skills-tags">
                    <span class="skill-tag">React Native</span>
                    <span class="skill-tag purple">Python</span>
                    <span class="skill-tag green">Data Science</span>
                    <span class="skill-tag orange">Cloud Computing</span>
                    <span class="skill-tag pink">AI/ML</span>
                    <span class="skill-tag teal">DevOps</span>
                </div>
            </div>
        </div>
        
        <!-- Bottom Navigation -->
        <div class="bottom-nav">
            <a href="#" class="nav-item active">🏠 Home</a>
            <a href="#coming-soon" class="nav-item">🔍 Search</a>
            <a href="#coming-soon" class="nav-item">📚 Learn</a>
            <a href="#coming-soon" class="nav-item">👤 Profile</a>
        </div>
    </div>
    
    <script>
        // Add click handlers for "Coming Soon" links
        document.addEventListener('DOMContentLoaded', function() {
            const comingSoonLinks = document.querySelectorAll('a[href="#coming-soon"]');
            comingSoonLinks.forEach(link => {
                link.addEventListener('click', function(e) {
                    e.preventDefault();
                    alert('🚧 Coming Soon!\n\nThis feature is under development and will be available soon.');
                });
            });
        });
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    """Render the CareerCarve home screen"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/coming-soon')
def coming_soon():
    """Placeholder page for coming soon features"""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Coming Soon - CareerCarve</title>
        <style>
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                display: flex;
                align-items: center;
                justify-content: center;
                min-height: 100vh;
                margin: 0;
                text-align: center;
            }
            .container {
                padding: 40px;
                background: rgba(255,255,255,0.1);
                border-radius: 20px;
                backdrop-filter: blur(10px);
            }
            h1 { font-size: 48px; margin-bottom: 20px; }
            p { font-size: 18px; opacity: 0.9; }
            .back-btn {
                display: inline-block;
                margin-top: 30px;
                padding: 12px 24px;
                background: rgba(255,255,255,0.2);
                color: white;
                text-decoration: none;
                border-radius: 25px;
                transition: background 0.3s;
            }
            .back-btn:hover {
                background: rgba(255,255,255,0.3);
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚧 Coming Soon!</h1>
            <p>This feature is under development and will be available soon.</p>
            <a href="/" class="back-btn">← Back to Home</a>
        </div>
    </body>
    </html>
    '''

def main():
    """Main function to run the Flask app"""
    print("🚀 CareerCarve Mobile App - Complete Self-Contained Version")
    print("=" * 60)
    print("📱 Open your browser and go to: http://localhost:8080")
    print("📱 Mobile view recommended for best experience")
    print("🔄 Press Ctrl+C to stop the server")
    print("=" * 60)
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=8080)

if __name__ == '__main__':
    main() 