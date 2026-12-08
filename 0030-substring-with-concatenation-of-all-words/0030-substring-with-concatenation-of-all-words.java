class Solution {
    public List<Integer> findSubstring(String s, String[] words) {
        List<Integer> ans = new ArrayList<>();
        int len = words[0].length(), count = words.length;

        Map<String, Integer> target = new HashMap<>();
        for (String w : words) target.put(w, target.getOrDefault(w, 0) + 1);

        for (int i = 0; i < len; i++) {
            Map<String, Integer> seen = new HashMap<>();
            int left = i, matched = 0;

            for (int right = i; right + len <= s.length(); right += len) {
                String word = s.substring(right, right + len);

                if (target.containsKey(word)) {
                    seen.put(word, seen.getOrDefault(word, 0) + 1);
                    matched++;

                    while (seen.get(word) > target.get(word)) {
                        String leftWord = s.substring(left, left + len);
                        seen.put(leftWord, seen.get(leftWord) - 1);
                        matched--;
                        left += len;
                    }

                    if (matched == count) ans.add(left);
                } else {
                    seen.clear();
                    matched = 0;
                    left = right + len;
                }
            }
        }
        return ans;
    }
}
