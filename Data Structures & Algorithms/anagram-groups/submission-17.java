class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        int len = strs.length;
        Map<String, List<String>> groups = new HashMap<>();
        for (int i=0; i<len; i++) {
            String word = strs[i];
            int[] key = new int[26];
            for (char c : word.toCharArray()) { key[c - 'a']++; }
            groups.merge(
                Arrays.toString(key), 
                new ArrayList<String>(List.of(word)),
                (o,v) -> {
                    o.addAll(v);
                    return o;
                }
            );
        }
        return new ArrayList<List<String>>(groups.values()); // groups.values() -> Collection, so must use List<String>
    }
}
