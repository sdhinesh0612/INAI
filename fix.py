with open('register.html', 'r', encoding='utf-8') as f:
    text = f.read()

bad_chunk = '''        <div class="form-group">
          <label class="lbl">Year</label>
          <select id="reg-year">
            <option value="">Select year</option>
            <option>1st Year</option><option>2nd Year</option>
            <option>Karnataka</option><option>Andhra Pradesh</option>
            <option>Telangana</option><option>Maharashtra</option>
            <option>Gujarat</option><option>West Bengal</option>
            <option>Others</option>
          </select>
        </div>
        <div class="form-group">
          <label class="lbl">Language</label>
          <input type="text" id="reg-language" placeholder="e.g. Tamil" />
        </div>'''

good_chunk = '''        <div class="form-group">
          <label class="lbl">Year</label>
          <div style="width:100%;">
            <select id="reg-year" onchange="handleOtherSelect(this)">
              <option value="">Select year</option>
              <option>1st Year</option><option>2nd Year</option>
              <option>3rd Year</option><option>4th Year</option>
              <option value="Other">Other (Type your own)</option>
            </select>
            <input type="text" id="reg-year-other" class="other-input" placeholder="Enter your year" style="display:none; margin-top:8px; width:100%; padding:11px 14px; background:var(--navy); border:1px solid var(--border); border-radius:10px; color:var(--offwht); font-size:13.5px; box-sizing:border-box;" />
          </div>
        </div>
        <div class="form-group">
          <label class="lbl">Branch</label>
          <div style="width:100%;">
            <select id="reg-branch" onchange="handleOtherSelect(this)">
              <option value="">Select branch</option>
              <option>CSE</option><option>IT</option><option>ECE</option>
              <option>EEE</option><option>Mechanical</option><option>Civil</option>
              <option value="Other">Other (Type your own)</option>
            </select>
            <input type="text" id="reg-branch-other" class="other-input" placeholder="Enter your branch" style="display:none; margin-top:8px; width:100%; padding:11px 14px; background:var(--navy); border:1px solid var(--border); border-radius:10px; color:var(--offwht); font-size:13.5px; box-sizing:border-box;" />
          </div>
        </div>
        <div class="form-group">
          <label class="lbl">State</label>
          <div style="width:100%;">
            <select id="reg-state" onchange="handleOtherSelect(this)">
              <option value="">Select state</option>
              <option>Tamil Nadu</option><option>Kerala</option>
              <option>Karnataka</option><option>Andhra Pradesh</option>
              <option>Telangana</option><option>Maharashtra</option>
              <option>Gujarat</option><option>West Bengal</option>
              <option value="Others">Others (Type your own)</option>
            </select>
            <input type="text" id="reg-state-other" class="other-input" placeholder="Enter your state" style="display:none; margin-top:8px; width:100%; padding:11px 14px; background:var(--navy); border:1px solid var(--border); border-radius:10px; color:var(--offwht); font-size:13.5px; box-sizing:border-box;" />
          </div>
        </div>
        <div class="form-group">
          <label class="lbl">Language</label>
          <input type="text" id="reg-language" placeholder="e.g. Tamil, English (comma separated)" style="width:100%; padding:11px 14px; background:var(--navy); border:1px solid var(--border); border-radius:10px; color:var(--offwht); font-size:13.5px; box-sizing:border-box;" />
        </div>'''

if bad_chunk in text:
    text = text.replace(bad_chunk, good_chunk)
    print("Found and replaced block 1")
else:
    print("Could not find block 1")

with open('register.html', 'w', encoding='utf-8') as f:
    f.write(text)
