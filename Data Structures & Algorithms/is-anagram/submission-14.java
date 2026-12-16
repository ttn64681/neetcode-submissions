class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.isEmpty() || t.isEmpty()) { return false; }
        int slen = s.length();
        int tlen = t.length();
        if (slen != tlen) { return false; }
        HashMap<Character, Integer> countS = new HashMap<>();
        HashMap<Character, Integer> countT = new HashMap<>();
        for (int i=0; i < slen; i++) {
            char cS = s.charAt(i);
            char cT = t.charAt(i);
            countS.merge(cS, 1, Integer::sum);
            countT.merge(cT, 1, Integer::sum);
        }
        // System.out.println(slen);
        // System.out.println(tlen);
        // System.out.println(countS.toString());
        // System.out.println(countT.toString());
        if (countS.equals(countT)) { return true; } 
        else { return false; }
    }
}
