#include <bits/stdc++.h>
using namespace std;

struct Node {
    char ch; int f; Node *left, *right;
};
struct Compare {
    bool operator()(Node* a, Node* b){ return a->f > b->f; }
};
void codes(Node* n,string s){
    if(!n->left && !n->right){ cout<<n->ch<<": "<<s<<endl; return; }
    codes(n->left,s+"0"); codes(n->right,s+"1");
}
Node* buildTree(priority_queue<Node*,vector<Node*>,Compare>& q) {
    // Merge two least frequent nodes
    while(q.size()>1){
        Node* a=q.top(); q.pop(); Node* b=q.top(); q.pop();
        q.push(new Node{'-',a->f+b->f,a,b});
    }
    return q.top();
}

int main(){
    priority_queue<Node*,vector<Node*>,Compare> q;
    q.push(new Node{'A',5,nullptr,nullptr});
    q.push(new Node{'B',9,nullptr,nullptr});
    q.push(new Node{'C',12,nullptr,nullptr});
    q.push(new Node{'D',13,nullptr,nullptr});
    codes(buildTree(q), "");
}

// THEORY
// Huffman: greedy lossless prefix coding. Merge the two lowest frequencies repeatedly. Left edge 0, right edge 1. Tree construction O(n log n), space O(n); printing/storing codes adds total code length (Python also copies codes during merges).
