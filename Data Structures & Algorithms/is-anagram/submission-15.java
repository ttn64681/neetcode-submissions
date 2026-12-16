class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.isEmpty() || t.isEmpty()) { return false; }
        int slen = s.length();
        int tlen = t.length();
        if (slen != tlen) { return false; }
        HashMap<Character, Integer> countS = new HashMap<>();
        for (int i=0; i < slen; i++) {
            countS.merge(s.charAt(i), 1, Integer::sum);
        }
        for (int i=0; i < tlen; i++) {
            countS.merge(t.charAt(i), -1, Integer::sum);
        }
        for (Map.Entry<Character, Integer> entry: countS.entrySet()) {
            if (entry.getValue() != 0) { return false; }
        }
        return true;
    }
}
