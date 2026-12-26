---
layout: page
title: Teaching
permalink: /teaching/
description: Courses I teach and have taught, and the students I supervise.
nav: true
nav_order: 2

# Course code links that are not in the CV. Course materials for current students are on eLearn and xLearn.
code_links:
  SEG2202: https://github.com/SinaAbdipoor/2603-seg2202
  SSK5603: https://github.com/SinaAbdipoor/MachineLearning_CS229
  SSK3101: https://github.com/SinaAbdipoor/SSK3101_Sem1_2020-2021
# Learning games built for a course.
game_links:
  BAI3184: https://sinaabdipoor.github.io/sunway-pulse-2050/
# Student apps from the "Optimize Anything" challenge (BAI3184, Dec 2026). Product names only, no student names.
# Screenshots live in assets/img/showcase/ so cards keep working if a student app goes offline.
showcase:
  - name: SportSmart
    img: sportsmart.jpg
    url: https://fan-wen-nee.github.io/SportSmart/
    summary: Picks the best 3 sports for your week within RM75.
    method: Hill climbing
    sdg: 8
  - name: Chop Chop!
    img: chop-chop.jpg
    url: https://lianyyh06.github.io/chop-chop/
    summary: Race a genetic algorithm to cook dinner the fastest.
    method: Genetic algorithm
    sdg: 3
  - name: Dont Get Fired
    img: dont-get-fired.jpg
    url: https://mewhacks.github.io/dont-get-fired/
    summary: Survive 3 days at a new job, then let ant colony optimization plan a better week.
    method: Ant colony optimization
    sdg: 8
    badge: Coolest Optimizer # won the public LinkedIn poll, Dec 2026
  - name: Rail of a Time
    img: rail-of-a-time.jpg
    url: https://soapcer.github.io/Rail-of-a-Time/
    summary: Build a railway head to head against an AI.
    method: Simulated annealing
    sdg: 11
---

{% assign cv = site.data.cv.cv.sections %}
{% assign students_page = site.pages | where: 'permalink', '/students/' | first %}
{% assign fame = students_page.students %}

<p class="lead-text">I have taught since {% include teaching_since.liquid %}, from algorithm design and English to optimization and machine learning. Course materials for my current students are on eLearn and xLearn.</p>

<section class="section">
  <h2>Teaching philosophy</h2>
  <p class="lead-text">We live in an era where many of us simply follow whatever our all-knowing AI lords tell us. That makes the ability to think more valuable than ever, and protecting it is the heart of my teaching.</p>
  <div class="split" role="img" aria-label="In class and in assessment: 80% pen and paper, 20% AI">
    <div class="split-pen" style="--w: 80%"><b>80%</b> pen and paper, thinking together</div>
    <div class="split-ai" style="--w: 20%"><b>20%</b> AI and creativity</div>
  </div>
  <div class="philosophy">
    <article class="tile">
      <h3><i class="fa-solid fa-chalkboard-user"></i> How I teach</h3>
      <p>A while ago, I noticed that relying too much on AI had made some of my own technical skills rusty. That changed how I teach. In class, I go fully traditional with a whiteboard and markers, and we figure things out together step by step. After class, I put AI to work, building LMS <a href="{{ page.game_links.BAI3184 }}">games</a>, interactive materials, and slides that help my students learn more. I have tested many approaches, and this mix makes the best use of our time.</p>
    </article>
    <article class="tile">
      <h3><i class="fa-solid fa-pen"></i> How my students learn</h3>
      <p>My students come to class with pen and paper. Each class starts with nothing but the learning objectives and an outline. Over the next 90 minutes or so, we build the content together through questions, discussion, and the occasional quick search. There is no monologue, and that's where I see the light bulb moments a deck of finished slides rarely gives. Once the ideas are clear on paper, students open their AI tools, apply what they just learned, and let their creativity go wild.</p>
    </article>
    <article class="tile">
      <h3><i class="fa-solid fa-scale-balanced"></i> How I assess</h3>
      <p>I assess the same way I teach, because what I care about most is critical thinking. Most of the grade comes from pen and paper assignments and quizzes that test real understanding. The rest rewards the best ideas and most creative solutions built with AI. This way, my students stay fluent with AI, and they stand apart from those who follow it blindly.</p>
    </article>
  </div>
</section>

<section class="section" id="showcase">
  <h2>Student showcase</h2>
  <p class="lead-text"><em>Optimize Anything, BAI3184, Dec 2026.</em> Teams of three had one week to pick a real problem, solve it with a method from the course, and use AI to turn it into a live app.</p>
  <div class="news-grid">
    {% for app in page.showcase %}
      <a class="news-card" href="{{ app.url }}">
        <div class="ph"><img src="{{ '/assets/img/showcase/' | append: app.img | relative_url }}" alt="{{ app.name }} app" loading="lazy">{% if app.badge %}<span class="badge-win"><i class="fa-solid fa-trophy"></i> {{ app.badge }}</span>{% endif %}</div>
        <div class="body">
          <time>{{ app.method }}&nbsp;· SDG&nbsp;{{ app.sdg }}</time>
          <h4>{{ app.name }}</h4>
          <p class="muted">{{ app.summary }}</p>
          <span class="more"><i class="fa-solid fa-arrow-up-right-from-square"></i> Try the app</span>
        </div>
      </a>
    {% endfor %}
  </div>
</section>

<section class="section">
  <h2>Courses</h2>
  {%- comment -%} A timeline from the newest university to the first, grouped by the last part of each summary {%- endcomment -%}
  {% assign unis = cv.Teaching | group_by_exp: 'c', "c.summary | split: ', ' | last" %}
  <p class="muted">{{ cv.Teaching.size }} courses at {{ unis.size }} universities since {% include teaching_since.liquid %}.</p>
  <div class="timeline">
    {% for u in unis %}
      {% assign newest = u.items.first.date | append: '' | slice: 0, 4 %}
      {% assign oldest = u.items.last.date | append: '' | slice: 0, 4 %}
      <div class="tl-group{% if forloop.first %} now{% endif %}">
        <div class="tl-head">
          <span class="tl-year">{% if newest == oldest %}{{ newest }}{% else %}{{ oldest }} to {{ newest }}{% endif %}</span>
          <h3>{{ u.name }}</h3>
        </div>
        <div class="course-grid">
          {% for c in u.items %}
            {% assign code = c.name | split: '(' | last | remove: ')' %}
            {% assign title = c.name | split: ' (' | first %}
            {% assign parts = c.summary | split: ', ' %}
            {% assign program = parts | shift | pop | join: ', ' %}
            <article class="course">
              <div class="course-top">
                <span class="code">{% if c.name contains '(' %}{{ code }}{% endif %}</span>
                <time>{% include cv_date.liquid date=c.date %}</time>
              </div>
              <h4>{{ title }}</h4>
              <p><span class="role">{{ parts[0] }}</span>{% if program != '' %}<span class="muted"> · {{ program }}</span>{% endif %}</p>
              {% assign first_code = code | split: ',' | first %}
              {% if page.code_links[first_code] %}<a class="more" href="{{ page.code_links[first_code] }}"><i class="fa-brands fa-github"></i> Course code</a>{% endif %}
              {% if page.game_links[first_code] %}<a class="more" href="{{ page.game_links[first_code] }}"><i class="fa-solid fa-gamepad"></i> Play the game</a>{% endif %}
            </article>
          {% endfor %}
        </div>
      </div>
    {% endfor %}
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Supervision</h2>
    <a class="more" href="{{ '/students/' | relative_url }}#hall-of-fame">Hall of Fame <span aria-hidden="true">→</span></a>
  </div>
  <div class="course-grid">
    {% for s in cv.Supervision %}
      {% assign parts = s.summary | split: ', ' %}
      <article class="course">
        <div class="course-top">
          <span class="code">{{ parts | last }}</span>
          <time>{{ s.start_date }} to {{ s.end_date }}</time>
        </div>
        {% assign star = fame | where: 'name', s.name | first %}
        <h3>{% if star %}<a href="{{ '/students/' | relative_url }}#hall-of-fame">{{ s.name }}</a>{% else %}{{ s.name }}{% endif %}</h3>
        {% if parts.size > 1 %}<p class="muted">{{ parts | pop | join: ', ' }}</p>{% endif %}
      </article>
    {% endfor %}
  </div>
  <p class="muted">Want to work with me? See <a href="{{ '/students/' | relative_url }}#postgraduate">Ph.D. and M.Sc. positions</a> or, for Sunway undergraduates, <a href="{{ '/students/' | relative_url }}#fyp">final year projects</a>.</p>
</section>

<section class="section" id="feedback">
  <h2>Student feedback</h2>
  <p class="lead-text">Were you in one of my classes? I'd love to hear from you. Your words help me teach better, and they help future students know what to expect.</p>
  <div class="philosophy">
    <article class="tile">
      <h3><i class="fa-solid fa-list-ol"></i> How to post</h3>
      <ol>
        <li>Sign in with GitHub below. It's free and takes a minute.</li>
        <li>Start with your course and semester, like "BAI3184, Sep 2026".</li>
        <li>Write a few honest sentences and press Comment.</li>
      </ol>
    </article>
    <article class="tile">
      <h3><i class="fa-solid fa-pen-to-square"></i> What to write</h3>
      <ul>
        <li>What was a typical class like?</li>
        <li>What did you learn, and what helped you most?</li>
        <li>What could be better?</li>
        <li>Would you recommend the course to a friend?</li>
      </ul>
    </article>
    <article class="tile">
      <h3><i class="fa-solid fa-circle-info"></i> Good to know</h3>
      <p>Please be fully honest. The good and the bad both help me grow. Your feedback is public and shows right away under your GitHub name, so just keep personal details like grades or student IDs out of it.</p>
    </article>
  </div>
  <div class="feedback-box">{% include giscus.liquid %}</div>
</section>
