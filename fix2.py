with open('register.html', 'r', encoding='utf-8') as f:
    text = f.read()

bad_chunk2 = '''      <div id="strong-skills-container">
        <div class="strong-skill-row" style="display:flex; gap:8px; margin-bottom:8px; align-items:center;">
          <select class="skill-subject inai-sel" style="flex:2; padding:11px 14px; background:var(--navy); border:1px solid var(--border); border-radius:10px; color:var(--offwht); font-size:13px; outline:none; appearance:none;">
            <option value="">Select subject</option>
            <option>DSA</option><option>Java</option><option>Python</option>
            <option>C</option><option>C++</option><option>OS</option>
            <option>DBMS</option><option>Networks</option><option>Math</option>
            <option>Web Dev</option><option>Machine Learning</option><option>Cloud</option>
          </select>
          <select class="skill-level" style="flex:1; padding:11px 14px; background:var(--navy); border:1px solid var(--border); border-radius:10px; color:var(--offwht); font-size:13px; outline:none; appearance:none;">
            <option value="Basic">Basic</option>
            <option value="Good" selected>Good</option>
            <option value="Expert">Expert</option>
          </select>
          <button type="button" onclick="removeSkillRow(this)"
            style="background:transparent; border:1px solid #374151; color:var(--red);
              border-radius:8px; padding:8px 12px; cursor:pointer; font-size:14px; flex-shrink:0;">?</button>
        </div>
      </div>'''

good_chunk2 = '''      <div id="strong-skills-container">
        <div class="strong-skill-row" style="display:flex; flex-direction:column; gap:8px; margin-bottom:8px;">
          <div style="display:flex; gap:8px; align-items:center;">
            <div style="flex:2;">
              <select class="skill-subject inai-sel" onchange="handleOtherSelect(this)" style="width:100%; padding:11px 14px; background:var(--navy); border:1px solid var(--border); border-radius:10px; color:var(--offwht); font-size:13px; outline:none; appearance:none;">
                <option value="">Select subject</option>
                <option>DSA</option><option>Java</option><option>Python</option>
                <option>C</option><option>C++</option><option>OS</option>
                <option>DBMS</option><option>Networks</option><option>Math</option>
                <option>Web Dev</option><option>Machine Learning</option><option>Cloud</option>
                <option value="Other">Other (Type your own)</option>
              </select>
              <input type="text" class="other-input skill-subject-other" placeholder="Enter your skill" style="display:none; margin-top:8px; width:100%; padding:11px 14px; background:var(--navy); border:1px solid var(--border); border-radius:10px; color:var(--offwht); font-size:13.5px; box-sizing:border-box;" />
            </div>
            <select class="skill-level" style="flex:1; padding:11px 14px; background:var(--navy); border:1px solid var(--border); border-radius:10px; color:var(--offwht); font-size:13px; outline:none; appearance:none;">
              <option value="Basic">Basic</option>
              <option value="Good" selected>Good</option>
              <option value="Expert">Expert</option>
            </select>
            <button type="button" onclick="removeSkillRow(this)"
              style="background:transparent; border:1px solid #374151; color:var(--red);
                border-radius:8px; padding:8px 12px; cursor:pointer; font-size:14px; flex-shrink:0;">?</button>
          </div>
        </div>
      </div>'''

if bad_chunk2 in text:
    text = text.replace(bad_chunk2, good_chunk2)
    print("Found and replaced block 2")
else:
    print("Could not find block 2")

with open('register.html', 'w', encoding='utf-8') as f:
    f.write(text)
