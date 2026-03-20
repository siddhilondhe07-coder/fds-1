
# coding: utf-8

# In[2]:


import numpy as ds
a=ds.array([1,2,3,4],)
print(a)
print(a.ndim)


# In[5]:


import numpy as ds
a=ds.array([[[[[2,9,7,1]]]]])
print(a)
print(type(a))
print("The dimention of a is:",a.ndim)


# In[11]:


import numpy as np
a=np.array([5.6,5.4])
print(a.dtype)


# In[12]:


import numpy as np
a=np.array([True])
print(a.dtype)


# In[13]:


import numpy as np
a=np.array([1,2,3,4])
print(a.dtype)


# In[14]:


import numpy as np
a=np.array([1,2,3,'4'])
print(a.dtype)


# In[15]:


import numpy as np
a=np.array([1,2,3,'4',True])
print(a.dtype)


# In[16]:


a=np.array([[1,2,3],[4,7,8]])
print(a)
print(a.ndim)


# In[17]:


a=np.array([1,7,18,4])
print(a)
print(a.ndim)


# In[18]:


a=np.array([[[1,2],[4,7],[2,4],[7,2]]])
print(a)
print(a.ndim)


# In[19]:


array=np.array([10])
print(a.ndim)


# In[20]:


a=np.array([[5],[10]])
print(a.ndim)


# In[30]:


a=np.array([1,2],ndmin=-4)
print(a.ndim)


# In[29]:


import numpy as ds
a=ds.array([1,2,3,4],ndmin=5)
print(a)
print(a.ndim)


# In[25]:


a=ds.array([])
print(a.ndim)


# In[28]:


import numpy as ds
a=ds.array([1,2,3,4],ndmin=0)
print(a)
print(a.ndim)


# In[27]:


a=ds.array([1,2,3,4])
print(a.dtype)


# In[31]:


import numpy as ds
a=ds.array([1,2,3,4],ndmin=50)
print(a)
print(a.ndim)


# In[32]:


import numpy as ds
a=ds.array([1,2,3,4],ndmin=30)
print(a)
print(a.ndim)


# In[33]:


import numpy as ds
a=ds.array([1,2,3,4],ndmin=35)
print(a)
print(a.ndim)


# In[34]:


import numpy as ds
a=ds.array([1,2,3,4],ndmin=32)
print(a)
print(a.ndim)


# In[35]:


import numpy as ds
a=ds.array([1,2,3,4],ndmin=33)
print(a)
print(a.ndim)


# In[36]:


a=np.zeros(2)
print(a)


# In[38]:


a=np.zeros([2,3])
print(a)


# In[39]:


a=np.ones(2,dtype=int)
print(a)


# In[40]:


a=np.ones([5,4])
print(a)


# In[41]:


a=np.ones([2,7])
print(a)


# In[42]:


a=np.eye(4)
print(a)


# In[46]:


a=np.eye(5,3,dtype=int)
print(a)


# In[47]:


a=np.eye(5,k=1,dtype=int)
print(a)

