import java.util.*;
public class Huffman {
static class Node {
    char ch; int f; Node left,right;
    Node(char c,int freq){ ch=c; f=freq; }
}
static void codes(Node n,String s){
    if(n.left==null && n.right==null){ System.out.println(n.ch+": "+s); return; }
    codes(n.left,s+"0"); codes(n.right,s+"1");
}
static Node buildTree(PriorityQueue<Node> q) {
    // Merge two least frequent nodes
    while(q.size()>1){
        Node a=q.poll(), b=q.poll();
        Node n=new Node('-',a.f+b.f); n.left=a; n.right=b; q.add(n);
    }
    return q.poll();
}

public static void main(String[] args){
    PriorityQueue<Node> q=new PriorityQueue<>(Comparator.comparingInt(n->n.f));
    q.add(new Node('A',5)); q.add(new Node('B',9));
    q.add(new Node('C',12)); q.add(new Node('D',13));
    codes(buildTree(q), "");
}
}

// THEORY
// Huffman: greedy lossless prefix coding. Merge the two lowest frequencies repeatedly. Left edge 0, right edge 1. Tree construction O(n log n), space O(n); printing/storing codes adds total code length (Python also copies codes during merges).
